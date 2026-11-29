#!/usr/bin/env python3
"""Tutor-side measures from a labeled transcript, for the tutor tips in the lesson report.

Usage: tutor_stats.py <labeled_transcript.md> <StudentName> [--tutor Tutor] [--split mm:ss]
Expects turn lines like:  **[12:34] Maria:** text   (default tutor label: Tutor)
Text in [square brackets] (analyst notes) is ignored. Run with `python3 -I`.

Prints, for the whole lesson and, with --split, for the part before and after that time
(for example where open conversation ends and tutor-led review begins):
  - student share of talk TIME (from turn start times); word share is shown beside it for context
  - tutor turns of 100+ words (long explanations): how many, and the longest
  - tutor questions, and how many were followed by a student answer of 15+ words
  - the share of student turns that are 5 words or fewer
  - tutor pace: median words per minute over tutor turns of 30+ words (approximate, see below)
  - tutor turns that stack two or more questions
  - student requests for repetition or help ("sorry?", "pardon", "what do you mean")
Pace is turn words divided by the time to the next turn's start, so pauses inside the turn
lower it; read it as a floor, and compare it with the student's level, not a fixed number.
These are counts to read, not scores. Judge the teaching by reading the transcript too.
"""
import re, sys

LONG_TURN = 100      # tutor words in one turn that count as a long explanation
OPEN_ANSWER = 15     # student words that make an answer a real answer
SHORT_REPLY = 5      # student words or fewer is a one-line reply
PACE_MIN_WORDS = 30  # tutor turns shorter than this are too short to time
TURN_CAP_SEC = 180  # a gap longer than this to the next turn is not speech time
PACE_MAX_SEC = 180   # a gap longer than this to the next turn is not speech time
REPEAT_RE = re.compile(
    r"\b(sorry\?|pardon|say (that )?again|once more|one more time|repeat|"
    r"what do you mean|i (don't|do not|didn't) (understand|get|catch)|"
    r"what does .{1,30} mean|slower|too fast)", re.I)


def parse(path):
    text = open(path, encoding="utf-8").read().split("\n---\n", 1)[-1]
    turns = []
    for m, s, who, body in re.findall(r"\*\*\[(\d+):(\d+)\] ([^:*]+):\*\* (.*)", text):
        clean = re.sub(r"\[[^\]]*\]", "", body)
        turns.append({"t": int(m) * 60 + int(s), "who": who.strip(), "body": clean,
                      "n": len(re.findall(r"[A-Za-z']+", clean))})
    # A turn lasts until the next turn starts (capped), so talk time is measured on the clock,
    # not in words. Pauses inside a turn count as that speaker's time. Set on the full lesson
    # so a phase split does not lose the last turn of each part.
    for i, t in enumerate(turns):
        gap = turns[i + 1]["t"] - t["t"] if i + 1 < len(turns) else 0
        t["sec"] = min(gap, TURN_CAP_SEC) if gap > 0 else 0
    return turns


def stamp(sec):
    return f"{sec // 60:02d}:{sec % 60:02d}"


def measure(turns, student, tutor):
    sw = sum(t["n"] for t in turns if t["who"] == student)
    tw = sum(t["n"] for t in turns if t["who"] == tutor)
    tt = [t for t in turns if t["who"] == tutor]
    long_turns = sorted(((t["n"], stamp(t["t"])) for t in tt if t["n"] >= LONG_TURN), reverse=True)
    questions = answered = 0
    for i, t in enumerate(turns):
        if t["who"] != tutor or "?" not in t["body"]:
            continue
        questions += 1
        nxt = next((u for u in turns[i + 1:] if u["who"] != tutor), None)
        if nxt is not None and nxt["who"] == student and nxt["n"] >= OPEN_ANSWER:
            answered += 1
    stacked = sum(1 for t in tt if t["body"].count("?") >= 2)
    paces = []
    for i, t in enumerate(turns[:-1]):
        gap = turns[i + 1]["t"] - t["t"]
        if t["who"] == tutor and t["n"] >= PACE_MIN_WORDS and 0 < gap <= PACE_MAX_SEC:
            paces.append(60 * t["n"] / gap)
    paces.sort()
    pace = paces[len(paces) // 2] if paces else None
    st = [t for t in turns if t["who"] == student]
    repeats = sum(1 for t in st if REPEAT_RE.search(t["body"]))
    short = sum(1 for t in st if t["n"] <= SHORT_REPLY)
    ssec = sum(t["sec"] for t in turns if t["who"] == student)
    tsec = sum(t["sec"] for t in turns if t["who"] == tutor)
    return {"student_sec": ssec, "tutor_sec": tsec, "student_words": sw, "tutor_words": tw, "tutor_turns": len(tt), "long": long_turns,
            "questions": questions, "answered": answered, "student_turns": len(st), "short": short,
            "stacked": stacked, "pace": pace, "pace_n": len(paces), "repeats": repeats}


def show(label, m):
    total = (m["student_words"] + m["tutor_words"]) or 1
    sp = 100 * m["student_words"] / total
    clock = (m["student_sec"] + m["tutor_sec"]) or 1
    cp = 100 * m["student_sec"] / clock
    print(f"{label}: talk time student {m['student_sec']/60:.0f} min ({cp:.0f}%), tutor {m['tutor_sec']/60:.0f} min ({100 - cp:.0f}%)")
    print(f"  words (context only): student {m['student_words']} ({sp:.0f}%), tutor {m['tutor_words']} ({100 - sp:.0f}%)")
    longest = ", ".join(f"{n} words at {t}" for n, t in m["long"][:3]) or "none"
    print(f"  tutor turns of {LONG_TURN}+ words: {len(m['long'])} of {m['tutor_turns']} (longest: {longest})")
    print(f"  tutor questions: {m['questions']}; followed by a student answer of {OPEN_ANSWER}+ words: {m['answered']}")
    pct = 100 * m["short"] / (m["student_turns"] or 1)
    print(f"  student turns of {SHORT_REPLY} words or fewer: {m['short']} of {m['student_turns']} ({pct:.0f}%)")
    pace = f"about {m['pace']:.0f} wpm over {m['pace_n']} turns" if m["pace"] else "not enough long tutor turns"
    print(f"  tutor pace: {pace}")
    print(f"  tutor turns stacking 2+ questions: {m['stacked']} of {m['tutor_turns']}")
    print(f"  student requests for repetition or help: {m['repeats']}")


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    tutor, split = "Tutor", None
    if "--tutor" in a:
        i = a.index("--tutor"); tutor = a[i + 1]; del a[i:i + 2]
    if "--split" in a:
        i = a.index("--split")
        mm = re.fullmatch(r"(\d+):(\d{2})", a[i + 1])
        if not mm:
            sys.exit("--split needs mm:ss")
        split = int(mm.group(1)) * 60 + int(mm.group(2)); del a[i:i + 2]
    path, student = a[0], a[1]
    turns = parse(path)
    if not any(t["who"] == student for t in turns):
        sys.exit(f"No turns found for speaker label '{student}' in {path}")
    show("Whole lesson", measure(turns, student, tutor))
    if split is not None:
        show(f"Before {stamp(split)}", measure([t for t in turns if t["t"] < split], student, tutor))
        show(f"From {stamp(split)}", measure([t for t in turns if t["t"] >= split], student, tutor))


if __name__ == "__main__":
    main()
