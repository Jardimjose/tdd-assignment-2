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


## 2026-12-26: splitting show() and adding tests for the app

**Phase:** 4

**What I did:**
- Created my branch `beatrice/app` and started on `show()` in `app.py`, which did too many things, trying to ensure that the single responsibility rule is followed.
- Moved the dice drawing into `display_dice()` and the round info into `display_round()`.
- Added two tests in `tests/test_ui.py`: one for "Game over" after the last round, and one that checks that the
  Possible column is cleared after scoring.
- Used Claude as an advisor for the steps and to check my code.

**What we decided together, and why:**
- Jose and I talked about where tests go: mine go in `test_ui.py` and test the app, not `game.py`, so it is easy to
  see who wrote what. I reverted my `totals()` test because of this.
- I opened an issue asking for `totals()` to work in the middle of a game, so that `show()` can use it.

**What went wrong, and what I learned:**
- When I moved the round info, one line was indented too far and "Game over" was no longer shown. All the tests
  still passed, because none of them checked it.
- I learned more about writing tests and the importance of writing tests before I write the code, even though I am tempted to just fix it.

**Commits:** da210f3, ce578fc, cdf07be, 134b02e, 6665464, 85e3961, d00c01e

## 2026-12-27: finishing the split of show() and using totals()

**Phase:** 4

**What I did:**
- Added a test in `tests/test_ui.py` that a new game clears an earned bonus. No other test checked this.
- Checked the test by breaking the code on purpose: it failed with '50', so it catches the mistake.
- Moved the scorecard part of `show()` into `display_scorecard()`, and removed the `# noqa: C901` from `show()`,
  because it is no longer too complex.
- Merged `development` into my branch, to get Chrispine's fix of `totals()`.
- Changed `display_scorecard()` to use `Game.totals()`, so the app no longer adds up the points or decides the bonus.
- Tested the end screen: `n` starts a new game, an earned bonus is shown, and each message appears at the right
  score limit.
- Used `parametrize` to run one test with five totals, and `monkeypatch` to replace `totals()`, so that I could
  choose the total.
- Used Claude as an advisor for the steps and to check my code.

**What we decided together, and why:**
- We talked about the merge today: Chrispine's fix of `game.totals()`, which I had asked for, was ready and merged.
  I wanted `show()` to use `Game.totals()` instead of counting by itself, and for that `totals()` also had to work
  in the middle of the game.

**What went wrong, and what I learned:**
- My first bonus test passed for the wrong reason: `n` was pressed inside the loop, so the bonus was never earned.
  This taught me that a passing test doesn't prove anything until you know why it passes. So with that said:
  1. I must make sure that the starting situation really happens. I did this by removing the `n`, and then the test
     failed and gave me '50'.
  2. I must actually see the test fail at least once. If the test can't fail, then there is no protection. Red and
     green is a great way to show this.
- When I removed the adding-up, I deleted an `if` line too many, and Python could not read the file.
  The game could not start until I put the `if` back. I also had to remove the last line that added to the total,
  because `totals()` had already added up the points and they would have been counted twice.
  If I find that I have deleted the wrong lines, I need to undo my actions, put them back and re-run the tests.
- I tested the end screen messages right at the limits, for example 250 and not 270.
  I did that because it is easy to confuse `>` and `>=`. It's best to take the lowest number that gives the message,
  in this case 250. If the sign is changed to `>`, the wrong message is shown and the test fails. That distinction is
  important, so that the wrong message is not shown for a total.

**Commits:** a082139, 6b428ca, d755c2a, 5d94c9b, 1e90dda, c89c1cc, a52b791, 6737bcd

## 2026-12-28: merging my work and splitting action_score()

**Phase:** 4

**What I did:**
- Merged `development` into my branch and opened pull request #6, with the split of `show()` and the UI tests.
  Jose merged it.
- Opened an issue for the group about the rule numbers that are written in both `app.py` and `game.py`.
- Checked that the tests protect `action_score()` by breaking it on purpose: I changed row 17 to 16.
- Moved the part that finds the category for a row into `category_selected()`. It returns `None` for a sum row.
- Removed the `# noqa` from `action_score()`. It was the last one in `app.py`.
- Used Claude as an advisor for the steps and to check my code.

**What we decided together, and why:**
- No decisions have been taken yet, but I opened an issue on GitHub for the group to talk about the main numbers in
  the game.

**What went wrong, and what I learned:**
- My first version of `category_selected()` had mistakes, but all the tests were green. The new method was not called
  by `action_score()`. The application was still using the original code, meaning the tests were not executing the new
  method. This means that passing tests do not mean that newly written code is correct. When `action_score()` started
  using the method, 58 tests went red and showed me what was wrong.
- I started cleaning up my code and then was reminded by Claude that it is not time to clean up the code yet. I needed
  to keep the original behaviour while I extracted the method. This made it easier to identify whether failures were
  caused by moving the code or by changes to the logic.

**Commits:** e427123, 9af5cb3
