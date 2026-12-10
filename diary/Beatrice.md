# Diary: Beatrice

A few lines after each work session, newest entry at the bottom. Copy the template for each new entry.
<!--
## YYYY-MM-DD: short title of the session *Phase 3 writing of the characteristion test*

**Phase:** 1–7

**What I did:**
-

**What we decided together, and why:**
-

**What went wrong, and what I learned:**
-

**Commits:** abc1234, def5678
-->


## 2026-12-09: writing the characterisation tests

**Phase:** 2

**What I did:**
- I worked on 5 assigned tests:
  - `test_first_roll_shows_the_dice`
  - `test_hold_before_rolling_is_refused`
  - `test_pressing_a_die_twice_releases_it`
  - `test_choosing_a_sum_row_is_refused` (Sum, Bonus, Total)
  - `test_score_of_each_category`
- I also went through `helper.py` to understand the `play` fixture and the `Screen` dataclass. By doing this I got a
  better understanding of how to write the tests.
- I encountered tests that needed repetition, so I used parametrization in a test that tests all 15 scoring
  categories.
- I made the test include the bugs, and marked them with `xfail` with `strict=True`. This was done for three
  categories: One pair, Two pairs and Full house.

**What we decided together, and why:**
- As a group we decided on different types of tests that we could write, and then took them all and divided them
  evenly so that everyone had an opportunity to write characterisation tests.

**What went wrong, and what I learned:**
- The hardest for me was understanding the for loop and the indexing. I thought that this was a bug, but it was my
  calculation that was incorrect. I was not treating n as the index number. How foolish.
- The fact that we had so many people working on one file was a headache, because while you are working you must
  remember to always pull, unlike when you have your own independent branch.

**Commits:** c33d669, f2715b6, b6481d0, de57e6d, 6854aa1, f16a96b


## 2026-12-10: fixing the failing tests after the split

**Phase:** 3

**What I did:**
- I helped with identifying and solving the problems in the code that was breaking. I also had the task to
  investigate the tests that failed after the separation of the code.
- Then I realised that I didn't have to change the tests as I had initially thought. All I had to do was to correct
  the status message references in `app.py`. Then I re-ran `uv run poe check`, fixed a formatting error, and the
  tests passed with that fix.
- The fix was easy: in `app.py`, `self.msg` was writing to the app itself, and another part was writing to the game.
  `show()` was displaying `self.game.msg`.
  - The fix: the messages now go to the game directly, via `self.game.msg`. All tests passed after this.
- Decision taken: because the tests we wrote were for the current state of the game, the thought came of moving the
  messages into `Game`, which would have been a lot easier to test. Then I realised that we would be rewriting the
  tests again, and that could be something to look at changing then. What mattered was that we have not changed the
  behaviour, and that the tests must test the current state and behaviour.

**What we decided together, and why:**
- We were guided by `PLAYBOOK.md`, and we decided which code would go into which file (`scoring.py`, `game.py` and
  `app.py`). We worked with each other, and everyone had a chance to work on a section and to commit the work that
  was done.

**What went wrong, and what I learned:**
- What went wrong was the failures that came with the code being split. I found that 4 tests failed. The application
  was updating `self.msg`, while the `show()` method was showing `self.game.msg`.
- I learnt about tags, and I saw that `before` is already tagged. I wanted to create one after we had moved the code,
  but I will try it in phase 6, with the tag `after`.
- I also learnt about coverage. I ran it and saw that it is at 94%. I learnt that the results show you the lines that
  have not been covered. I identified that these were the end screen and rolling after the game was over. The dead
  code (`old_bonus`) was also in this list. So I think that the tests we wrote in the previous phase are enough to protect the
  behaviour while we rewrite the code.

**Commits:** df1ec0e, 7df1d1f

