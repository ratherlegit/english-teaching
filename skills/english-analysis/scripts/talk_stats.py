#!/usr/bin/env python3
"""Talk-time share, longest turns and filler counts from a labeled transcript.

Usage: talk_stats.py <labeled_transcript.md> <StudentName> [TutorLabel]
Expects turn lines like:  **[12:34] Maria:** text   (default tutor label: Tutor)
Text in [square brackets] (analyst notes) is ignored. Run with `python3 -I`.
Report fillers as raw counts; judge which "like" uses are real fillers by reading.
"""
import re, statistics, sys

TURN_CAP_SEC = 180   # a gap longer than this to the next turn is not speech time
PACE_MIN_WORDS = 30  # shorter turns are too short to time

FILLERS = ["like", "i don't know", "uh", "um", "you know", "yeah", "so", "maybe",
           "i suppose", "i think", "i believe", "actually", "basically"]

def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    path, student = sys.argv[1], sys.argv[2]
    tutor = sys.argv[3] if len(sys.argv) > 3 else "Tutor"
    text = open(path).read().split("\n---\n", 1)[-1]
    turns = re.findall(r"\*\*\[(\d+):(\d+)\] ([^:*]+):\*\* (.*)", text)
    words = {student: 0, tutor: 0}
    mine, longest = [], []
    for m, s, who, body in turns:
        body = re.sub(r"\[[^\]]*\]", "", body)
        n = len(re.findall(r"[A-Za-z']+", body))
        if who in words:
            words[who] += n
        if who == student:
            mine.append(body)
            longest.append((n, f"{m}:{s}"))
    total = sum(words.values()) or 1
    print("words:", words, {k: f"{100*v/total:.0f}%" for k, v in words.items()})
    # Time share and speaking speed come from turn start times: a turn "lasts" until the next
    # turn starts, so pauses inside it count as speech time. Speed is therefore a floor
    # (Preply's own figure for the same student ran about 10 to 15 percent higher).
    secs = {student: 0.0, tutor: 0.0}
    paces = []
    stamps = [(int(m) * 60 + int(s), who, body) for m, s, who, body in turns]
    for i, (t0, who, body) in enumerate(stamps[:-1]):
        gap = min(stamps[i + 1][0] - t0, TURN_CAP_SEC)
        if who in secs and gap > 0:
            secs[who] += gap
            n_t = len(re.findall(r"[A-Za-z']+", re.sub(r"\[[^\]]*\]", "", body)))
            if who == student and n_t >= PACE_MIN_WORDS:
                paces.append(60 * n_t / gap)
    tsec = (secs[student] + secs[tutor]) or 1
    print(f"talk time: {student} {secs[student]/60:.0f} min ({100*secs[student]/tsec:.0f}%), "
          f"{tutor} {secs[tutor]/60:.0f} min ({100*secs[tutor]/tsec:.0f}%)  "
          f"[word share above can understate a slower speaker]")
    if secs[student] > 0:
        med = f"{statistics.median(paces):.0f} over {len(paces)} turns of {PACE_MIN_WORDS}+ words" if paces else "too few long turns"
        print(f"{student} speaking speed: about {60*words[student]/secs[student]:.0f} wpm overall "
              f"(floor), median {med}")
    print(f"{student} turns: {len(longest)}; longest (words, time): {sorted(longest, reverse=True)[:5]}")
    low = " ".join(mine).lower()
    n = max(len(re.findall(r"[a-z']+", low)), 1)
    for f in FILLERS:
        c = len(re.findall(r"\b" + re.escape(f) + r"\b", low))
        print(f"  {f!r}: {c} ({100*c/n:.1f}% of {student}'s {n} words)")

if __name__ == "__main__":
    main()
