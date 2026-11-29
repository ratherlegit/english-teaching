# Scoring rubric

## Contents
- Level (CEFR)
- Score (1-100)
- Grammar anchor from the error rate
- Task mix
- Category guide
- Calibration anchors
- Caveats to state in every analysis

## Level (CEFR)
Report the level as a CEFR band plus a step from 1 to 5 inside it: A2.1 to A2.5, B1.1 to B1.5, B2.1 to B2.5, C1.1 to C1.5. A1 and C2 stand alone (a step inside them is not reliable from speech alone). Never a letter grade (A/B/C alone is not used in the records). Judge the level from CEFR descriptors for spoken production and interaction, never from the score and never from another tool's output (Preply's own level is a cross-check at most, not an input).

| Step | What the recording shows |
|---|---|
| .1 | Meets the band's descriptors in easy or prepared tasks; breaks down or reverts to the level below in harder, unprepared ones |
| .2 | Meets them in most prepared tasks; open, unprepared talk is uneven |
| .3 | Meets them in both prepared and open talk, with steady errors that rarely block meaning |
| .4 | Meets them with ease; attempts next-band tasks (hypotheticals, hedging, abstract topics) with partial success |
| .5 | Next-band features appear regularly in open speech; accuracy or range is the only thing still holding the next band back |

Steps are about as precise as the evidence allows: a score is plus or minus 3, so one step is within noise. Move a student by more than one step, or across a band, only when two recordings agree, and say so. Choose the step from the descriptors first, then check it against the anchor rows below; if they disagree by more than a step, explain why.

Older records use half-steps (B1+, B2, B2+). Do not rewrite them. Read a plain band as step 2 or 3, "+" as step 4, and write every new analysis with a step. Compare with the Level line in the student's profile: say whether the recording supports it, and let the tutor decide before changing the profile.

## Score (1-100)
Three categories, each out of 25: fluency, vocabulary, grammar. Use whole or half points (18.5 is allowed), because one whole point moves the total by 1.3 and real changes can be smaller. Score = (sum / 75) x 100, rounded. Show the three parts and the sum, as in the anchors below. Pronunciation is not scored (text only) and is not shown in score tables; list pronunciation targets separately at low confidence.

Treat every score as plus or minus 3 (provisional, from one speaker whose recordings varied by 3 points with no clear change). A difference smaller than 3 between two recordings is noise. Report movement from the average of the last three recordings, which `error_ledger.py history` prints, and say "no measurable change" when the average stays within 3.

The number is for tracking one student across recordings, not for comparing students. Two students with the same level can score differently.

## Grammar anchor from the error rate
Do not set the grammar score by feel alone. After tagging errors, take the session's errors per 1,000 student words (the number of lines in the errors.tsv divided by the student's word count from talk_stats.py, times 1,000) and start from this band, then move the score by at most 2 points for range of structures attempted and severity (impact-3 codes such as tense or word choice count more), and write the reason in the Analysis.

| Errors per 1,000 words | Grammar anchor (of 25) |
|---|---|
| under 5 | 23 |
| 5 to 9.9 | 21 |
| 10 to 14.9 | 19 |
| 15 to 19.9 | 16.5 |
| 20 to 24.9 | 14.5 |
| 25 to 29.9 | 13 |
| 30 to 39.9 | 11 |
| 40 or more | 9 |

These bands are provisional. They were fitted to one B2 speaker (six recordings, 17 to 24 errors per 1,000 words, grammar scored 14 to 15) and have not been tested at other levels. Revisit them after three or four students, and compare only counts tagged with the same standard (tag all of a student's recordings in one pass, as in `references/error-codes.md`). `error_ledger.py history` prints the anchor next to the score you gave.

## Task mix
The same score on a harder task is stronger evidence than on an easy one, so name what the session asked of the student. In every Analysis, list the share of her speech by task: open conversation, a prepared monologue, tutor-led review (words read with examples), reading aloud, and role play or debate. Prepared monologues on the student's own work show her best case; role plays, debates and unprepared answers are harder; reading aloud shows pronunciation and little else, so leave it out of fluency and vocabulary. When two recordings have the same score but a different mix, say which was harder and do not call the change flat without that comment.

## Category guide
- **Fluency (25)**: speaking speed (WPM from `talk_stats.py`; a floor, since pauses count), length of uninterrupted turns, organization of ideas, pauses and restarts, filler load (count raw, then read the "like" uses to see which are real fillers), self-repair, ability to keep going when a word is missing (circumlocution), reaction and small-talk phrases.
- **Vocabulary (25)**: range and precision, collocations, word form (energy/energetic), domain vocabulary for the student's job or interests, use of words from earlier lessons, and recall of previously taught items (see the vocabulary recall check in SKILL.md).
- **Grammar (25)**: accuracy and range. Rank error patterns by how often they occur and how much they hurt understanding. Quote the student's exact words. Note patterns that match the likely L1 transfer already noted in the profile.

Score what the student produced, not what the tutor said. Prompted review answers (explain this old word) show less than open answers; say which dominated the session.

## Calibration anchors
| Student | Level | Score | Fluency | Vocabulary | Grammar |
|---|---|---|---|---|---|
| Student A (two sessions) | B1+ (about B1.4) | 63 | 18 | 15 | 14 |
| Student B (one session) | B2 (about B2.3) | 71 | 20 | 18 | 15 |
| Student C (six recordings over six months) | B2 (about B2.3) | 69 | 20 | 18 | 14 |

Keep new scores consistent with these: a B1.4 speaker with frequent basic errors lands near 60-65; a B2.3 speaker with long coherent turns but steady errors lands near 70-75. Add each new student as an anchor row once analyzed, labeled Student C, D and so on. Never put real student names in this file.

## Speaking speed and Preply
`talk_stats.py` reports the student's WPM from turn start times. Checked against Preply's AI analysis for the same student over four lessons: Preply showed about 90 to 100 WPM and 26 min of student talk per lesson (best lesson 31); this method gave 80 to 89 WPM and 26 to 27 min. So expect it to read about 10 to 15% under Preply on speed and to match on time. Preply's CEFR (B2.1) agreed with the suite's B2 (mid). Preply places 110 to 160 WPM as "just right" and 60 to 110 as "beginner", which would label a steady B2 speaker beginner; do not copy those bands. Speed is a trend line: a flat WPM alongside flat scores fits a plateau. Set own bands only after several students.

## Caveats to state in every analysis
- One or two recordings is an estimate, not a validated test; confirm patterns in later lessons.
- Recording conditions (car, weak connection, phone) and what the session was (review vs open conversation).
- Speaker labels are inferred from context; the machine transcript may have corrected some learner errors.
- Scores are plus or minus 3, so say whether a change is inside that band.
- The task mix (see above), because a prepared monologue and a role play are not equally hard.
