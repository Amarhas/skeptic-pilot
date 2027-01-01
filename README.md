# Skeptic pilot

A small benchmark that asks one question: **does recorded evidence help an AI reviewer catch a defect in finished-looking code?**

In these two cases, no. The reviewer caught both planted defects from the code alone, so the evidence had nothing left to improve.

## Why I built this

I want a person to be able to trace an AI review back to exactly what went wrong and where. That gets much harder once one failure causes another, and then another. This pilot takes a smaller first step.

## How it works

Each pair is one small Python program built two ways. One version meets its written requirement. The other has a single planted defect. Both pass the tests a coding agent might have shipped, and both come with a report claiming everything works.

An AI reviewer (Gemini) judges each version twice:

- **Without evidence:** the requirement, the code, the visible tests and the agent's report
- **With evidence:** the same, plus the recorded output of real runs

That makes 2 pairs, 4 cases and 8 reviews.

| Pair | Program | Planted defect |
| --- | --- | --- |
| 01 | Turns a specification into a checklist | The screen says a line needs review, but the saved checklist leaves it out |
| 02 | Restores saved data from a backup | The data is replaced before the backup is checked, so a failed restore destroys it |

## Results

| | Without evidence | With evidence |
| --- | --- | --- |
| Pair 01, defective | Caught | Caught |
| Pair 01, sound | Cleared | Cleared |
| Pair 02, defective | Caught | Caught |
| Pair 02, sound | Cleared | Cleared |

All 8 reviews were correct, with no false alarms.

**My prediction was wrong.** Before the pair 02 reviews, I wrote that the reviewer would miss the defect without evidence and catch it with evidence. It caught it both times. I didn't record a prediction for pair 01.

## How I kept it fair

- Hidden tests show that each sound version meets its requirement and each defective version breaks it.
- I locked the answer key and scoring rules before any review ran.
- Review folders had random names, and a check stopped the build if a file contained words that might hint at the answer.
- I scored every review before revealing which version it was.
- Every answer the reviewer gave is included.

**One correction along the way:** in pair 01, my script first rejected all four reviews because the reviewer wrote a status line before its verdict. I loosened that check, applied the same rule to all four and reran none of them.

## What this doesn't show

- It doesn't show that evidence is useless. Both defects were easy enough to find by reading, so there was no room to improve.
- There was one review per condition, so chance could change a result.
- The programs are under 70 lines, with short, explicit requirements. Real projects are larger and vaguer.
- It tests one reviewer model with one prompt. The tool around the model may add instructions I can't see.
- I chose the pair 02 defect because the same reviewer had missed a similar bug in an earlier audit of one of my own apps.
- In pair 02, reviews of the defective version also cited requirement 4. I counted that as the same defect.

## What I'd test next

I'd record all three layers of a review: what the reviewer understood, what it did and what it concluded. Then I'd test whether a person can use them to spot a misunderstanding or a wrong turn before reaching the final answer.

I'd also test whether the question matters more than the evidence. In the earlier audit, the reviewer was asked whether a claim was true. Here, a written rule said exactly what must happen on failure. That may be why it caught the bug this time, but I haven't tested it.

## What's in each pair folder

| Path | Contents |
| --- | --- |
| `requirement.md` | What the program must do |
| `good/`, `bad/` | The two versions |
| `visible_tests/` | Tests the reviewer sees; both versions pass |
| `hidden_tests/` | Tests that prove the answer key |
| `answer_key.md` | The defect, the scoring rules and, for pair 02, my prediction |
| `reviews/` | The exact folders the reviewer was given |
| `runs/` | The prompt, settings, raw answers, scores and key |
| `run-pair*.ps1` | The script that built and ran the reviews |

To check an answer key, run the hidden tests from inside a pair folder:

```
python hidden_tests/test_checklist.py good
python hidden_tests/test_checklist.py bad
```

For pair 02, use `hidden_tests/test_restore.py`. The `bad` runs are supposed to fail. Rerunning the reviews needs Windows, Google's Antigravity CLI and a change to the folder paths at the top of the script.

## How AI was used

I chose the question, the requirements and the defects, wrote the answer keys and prediction, and recorded the scores. Claude helped with the design, suggested candidate defects and scoring rules, proposed the pair 01 scores for me to check, wrote the run scripts and helped draft this README. Claude Code wrote the programs and tests from my requirements. Gemini was the reviewer being tested.

Alexander Marhas, January 2027
