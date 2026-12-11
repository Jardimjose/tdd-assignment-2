# Diary: Chrispine

A few lines after each work session, newest entry at the bottom. Copy the template for each new entry.

<!--
## YYYY-MM-DD: short title of the session

**Phase:** 1–7

**What I did:**
-

**What we decided together, and why:**
-

**What went wrong, and what I learned:**
-

**Commits:** abc1234, def5678
-->


## 2026-12-06: Running the game to run, and learning its rules.

**Phase:** 1

**What I did:**
- Cloned the project and tried to start the game with `python3 app.py` from `src/yatzy`. It failed with
  `No module named 'rich'`, because I used the system Python and not the project's environment.
- Ran `uv sync` and started the game with `uv run poe play` from the project root instead.
- Played the game to learn the rules of Yatzy, which I had never played before: the 15 rounds, the three rolls,
  holding dice, the upper section and the bonus, and what each category in the lower section needs.
- Compared the Possible column with the rules in `README.md` to find wrong scores.

**What went wrong, and what I learned:**
- At first the game showed only four dice. My terminal was not wide enough, and the README says the game needs at least 100. Making the window wider fixed it.
- I learned that our game is Scandinavian Yatzy, and that rules found online are often for the American Yahtzee, which scores differently. The README is the only reference for our tests.

**Commits:** none


## 2026-12-09: characterisation tests

**Phase:** 2

**What I did:**
- Wrote my tests from our shared list:
  - `test_hold_after_the_last_roll_is_refused`: after three rolls, holding a die is refused with a message.
  - `test_fourth_roll_is_refused`: a fourth roll is refused, and the dice from the third roll stay.
  - `test_category_used_twice_is_refused`: a used category is refused, the first score stays, and the round does not move on.
  - `test_sum_row_after_two_upper_categories`: the Sum row adds up the upper section, and the Possible column shows how far it is to 63 (`19/63`).
- Placed each test next to the tests on the same topic, after Jose had ordered the file, instead of at the bottom.
- Committed after each test, with `uv run poe check` green.

**What we decided together, and why:**
- We divided the tests evenly between us, so that everyone learned to write characterisation tests with
  `helper.py`.

**What went wrong, and what I learned:**
- My tests could not run: `No module named 'yatzy'`. macOS had marked the environment's `.pth` file as hidden, and Python skips hidden `.pth` files, so it could not find our code in `src`. It came back several times, because every `uv run` can re-create the file. Running `chflags -R nohidden .venv` and then `uv run --no-sync ...` in the same command worked around it.
- In the fourth roll test, the number of dice is part of the test: I give exactly 15 values for three rolls. If the game rolled a fourth time, the helper would run out of dice and fail.
- The same assert, like `"Round 2 of 15" in screen.info`, can appear in many tests and check a different rule in each: every test starts a new game.
- A docstring must be the first line inside the function. Above the `def`, Python ignores it.
- I changed the message of a commit before pushing it with `git commit --amend`. I learned to only amend a commit that is not pushed yet, and to name the file in `git add` instead of using `git add .`.

**Commits:** 88f2738, f0b0faf, f2c086e, b10a714


## 2026-12-10: the bonus test, and splitting the code

**Phase:** 2 and 3

**What I did:**
- Wrote a test for the bonus at exactly 63 that expects the correct value (50), marked with `xfail(strict=True)`because of the known bug (`u > 63` instead of `u >= 63`) (4d5f834).
- Changed it after feedback from the group: it now tests a sum above 63 (69), where the game already gives the bonus, and has no `xfail` (518873a).
- In the split, I moved the scoring of a category into `Game.score_category(c)` in `game.py` and connected `app.py`to it (54f12dc). The method takes the name of a category instead of the row of the table, and returns `True` if the score was taken and `False` if it was refused.

**What we decided together, and why:**
- Julia's `test_bonus_at_exactly_63` already pinned down the bug at exactly 63, so my first bonus test repeated it. We kept hers, and I changed mine to test the bonus above 63. Together the two tests show both sides of the bug: 63 gives no bonus today, and 69 does.
- Which row of the scorecard is which category is layout, so it stays in `app.py`. `game.py` only knows the names of the categories, and nothing of Textual.
- We moved the code as it was, with the bugs and the messages, and leave the fixes to phase 4, so that the
  characterisation tests stayed green.

**What went wrong, and what I learned:**
- A failing test must not be pushed without `xfail`: it turns `uv run poe check` red for the whole group. With strict=True`, the test turns red again when the bug is fixed, as a reminder to remove the mark.
- The bonus bug only shows at exactly 63. Above 63, `>` and `>=` give the same answer, so a test there passes both before and after the fix. It protects the fix instead of showing the bug.
- Several of us edited `app.py` at the same time during the split, so `git pull` before each step was important.

**Commits:** 4d5f834, 518873a, 54f12dc
