# Says Who? Report

Model: gemini-3.5-flash-lite for all saved runs.

## Investigation 1: hidden policy conflict (Q7)
A Rs 801 order: P7 gives free delivery from Rs 999, P8 from Rs 799.
The original bot picked Rs 799 and did not mention the clash.
Repeats: failed 3 out of 3.
Changed detail (C1): Rs 801 to Rs 1001. I predicted free with no
conflict. The bot said free.

## Investigation 2: rule not applied (Q2)
The bot gave the 30-day rule but not the last return date.
Repeats: failed 3 out of 3.
Changed detail (C2): January to March. The expected date is 6 April.
I first guessed 7 April and corrected it before testing.
The bot still gave no date.

## What I learned
The original bot often quoted a rule without checking all the rules
or applying it to the customer's details.

## The fix
The answer function now makes two calls: one checks the rules,
missing facts and calculations; the second writes the reply.
- Version 1 asked for an order date it could have deduced.
- Version 2 failed Q8: it said Rs 900 met a Rs 999 limit.
- Version 3 (final) compares each limit separately.
Results from version 2 are in results/original_v1.csv.

## Scores (correct answers)
| Set | Original | Final |
|---|---|---|
| 10 original questions | 6 | 9 |
| 3 reserved questions | 3 | 3 |

The final bot had 1 unsupported answer (Q1: a claim about dispatch).

## Limitations
- No measured gain on the reserved questions. The original bot already
  passed them, and they did not test the failures I was fixing.
- The fix uses two calls instead of one and can be wordier (Q9, U1).
- Replies can vary: the original bot answered Q8 differently in two runs.

## Problems during testing
Gemini returned HTTP 503 errors, so I used a loop that retried every
30 seconds with the same code and model.

## AI assistance
Claude (an AI assistant) helped check and word the questions and
expected answers, suggested the reserved topics, wrote the code for
the fix, suggested the labels and drafted this report.

## Demo video
https://youtu.be/Iyrt4oYtP94