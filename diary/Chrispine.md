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

## 2026-12-26: Bug fixing and preparation of game rules tests

**Phase:** 4

**What I did:**

- I worked on Beatrice's issue #2, where the `totals()` method raised a `KeyError` when the upper section had not yet been scored. I created the branch `chrispine/fix-totals` from Beatrice's branch `beatrice/app`, so her red test was already there, and fixed the problem by replacing `self.sc[x]` with `self.sc.get(x, 0)`. I then removed the `xfail` marker and created pull request #3.

- I started working on my assigned part of the Yatzy project, which focuses on the game rules. These include category
  scoring, possible scores, game rounds, score totals and bonuses.

- I created a separate branch, `chrispine/game-rules`, and prepared a test checklist covering the different behaviours
  that I intend to test.

- I created the skeletons for all 14 planned unit tests in `tests/test_game_rules.py`, committing them separately
  according to their respective topics.

**What we decided together, and why:**

- Jose and I divided the responsibilities of the game module. Jose is responsible for dice-related functionality, while
  I am responsible for testing the game rules.

- We decided to use separate test files to reduce the possibility of merge conflicts when working independently
  on different branches.

- I compared my planned tests with Jose's tests to avoid unnecessary duplication and ensure that our tests complement
  each other.

- We also discussed the correct order of the TDD process and agreed to follow the Red-Green-Refactor cycle.

**What went wrong, and what I learned:**

- I encountered a challenge involving Git branch tracking. Because the branch `chrispine/fix-totals` was made from `beatrice/app`, it tracked her branch, and a plain `git push` could have pushed onto it. I pushed with `git push -u origin chrispine/fix-totals` instead, and learned the importance of setting the correct upstream branch when creating and pushing a new branch.

- While fixing Beatrice's issue, I learned how the dictionary method `.get()` can provide a default value when a key
  does not exist, preventing unnecessary exceptions.

- I also gained a better understanding of the difference between fixing a bug and refactoring code. A bug fix changes incorrect behaviour, while refactoring improves the code structure without changing its behaviour.

**Commits:** `0c28f98`, `0fc0a9c`, `a5d09df`, `fceb6b7`,`e416cd2`, `0ecf11c`

## 2026-12-27: Game rules testing and scorecard initialisation

**Phase:** 4

**What I did:**

- I continued working on the test skeletons that I created the previously. I implemented some unit tests, committing
  each test individually and updating my test checklist.

- The tests covered the following areas:
  - **Scoring a category:** Seven tests covering scoring before and after rolling, duplicate category selection,
    error messages, turn progression and sacrificing a category with zero points.
  - **Possible score:** Two tests verifying the possible score before and after rolling the dice.
  - **Game rounds:** One test verifying that the game ends after 15 rounds.

- I introduced a new feature using TDD that allows a game to be initialised with an existing scorecard through
  `Game(scorecard=None)`.

- I first wrote a failing test and marked it with `xfail`. I then modified the `Game.__init__()` method to support the new      feature. This makes it easier to test score totals and bonuses without having to play all 15 rounds.

**What we decided together, and why:**

- Jose and I agreed that I should complete my tests before he merges my branch into his and begins refactoring.
  Since we both work on `game.py`, this reduces the risk of merge conflicts.

- We continued using separate test files to avoid unnecessary conflicts and overlapping responsibilities.

- I decided to complete my tests before refactoring so that the existing behaviour is protected by the tests
  when changes are made to the code.

**What went wrong, and what I learned:**

- Most of my tests passed on the first attempt. I learned that these are characterisation tests, which document
  existing behaviour and help detect unintended changes during refactoring.

- I learned that assigning predetermined dice values to `game.d` makes the tests predictable and prevents random
  dice results from affecting the expected outcomes.

- I also understood the importance of testing one behaviour at a time. This makes it easier to identify
  the specific problem when a test fails.

- I encountered a Git issue where my Green commit had not been pushed to the remote repository. The message stating
  that my branch was ahead by one commit helped me identify the problem, which I resolved by pushing again.

**Commits:** `704e233`, `ca6236d`, `fb3d70c`, `b6db088`,`2a86bfa`, `3b9d121`, `308abff`, `0fd9bb0`, `b3f57e7`,
`2f94729`, `6e68853`, `2d24160`

## 2026-12-28: Score calculations, bonus testing and pull requests

**Phase:** 4

**What I did:**

- I created pull request #4 to merge my game rules tests and the scorecard initialisation feature into the `development`
  branch. The pull request was successfully merged.

- I reviewed Jose's pull request #5, which included the `start_round()` method and new messages for holding and
  game-over situations. I approved the pull request after providing feedback on an unnecessary comment and method
  formatting.

- I implemented the remaining three unit tests using a game initialised with an existing scorecard:
  - Verifying that the upper section total includes only the six upper categories.
  - Verifying that a score of exactly 63 qualifies for the bonus (first as a red test with `xfail`).
  - Verifying that a score of 62 does not qualify for the bonus.

- I identified and fixed a boundary-condition bug in the `totals()` method. Instead of calculating the bonus using
  the condition `u > 63`, the method now uses Julia's `upper_section_bonus()` function.

- I removed the `xfail` marker and updated the existing characterisation test to reflect the corrected behaviour.

- I merged the latest changes from `development` into my branch before creating pull requests and opened a new
  pull request for the bonus-related changes.

**What we decided together, and why:**

- We agreed that the bonus calculation rule should be implemented in `scoring.py`, while `game.py` should use
  the result when calculating the total score. This reduces duplication and improves separation of responsibilities.

- Following Beatrice's issue #7, we agreed on Discord to replace duplicated numerical values with named constants:
  `BONUS_LIMIT` and `BONUS` in `scoring.py`, and `ROUNDS` and `ROLLS` in `game.py`. Julia's `scoring.py` still uses
  the lowercase names `bonus_limit` and `bonus`, so they will be renamed to match.

**What went wrong, and what I learned:**

- I discovered that the bonus rule was duplicated in `app.py` and `game.py`. I learned that maintaining the
  same rule in multiple places can cause inconsistent behaviour and make maintenance more difficult.

- The boundary tests for scores of 62 and 63 helped me understand the importance of testing values immediately
  below and exactly at a specified limit.

- I experienced difficulties using Vim during a Git merge. I learned that `git merge --no-edit` can complete a merge
  that requires a merge commit without opening the editor.

- I also learned that a pull request includes the changes between its source and target branches, rather than only
  an individual test. After a pull request has been merged, additional changes can be submitted through a new pull
  request.

**Commits:** `ac0a76b`, `cf2b4ed`, `4f968ab`, `b545d1a`
