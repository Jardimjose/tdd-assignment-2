# Diary: Jose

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

## 9 December: characterisation tests

**Phase:** 2

**What I did:**
- Tests: #10 (holds and dice reset after scoring), #15 (zero points is a sacrifice) and #19 (a whole game to
  the end screen).
- Helpers in `tests/helper.py`: `empty_scorecard()`, `roll_hold_reroll_and_score()`, `CATEGORIES` and
  `play_whole_game()`. I made them because the same lines were repeated in several tests. A helper with a clear
  name makes each test shorter and says what it does, and a fix in one place fixes every test that uses it.

**What I learned:**
- **Print the screen before writing the asserts.** While writing the tests, I found it helpful to print what the
  screen looked like first. It showed me what the messages and scores actually were at that point in the game.
  This suits characterisation tests, because the point is to pin down what the game does today, not what I think
  it does. I added `assert False` to make the test fail on purpose, because pytest only shows the printed output
  of a failing test. When a test passes, it only counts it as passed.
- **Work out the expected values by hand.** For the whole-game test, I used the same dice, `[1, 2, 3, 4, 5]`, in
  all 15 rounds and calculated the total (45) on paper before running it. I picked dice with no pairs so that the
  known bugs in *Two pairs* and *Full house* could not change the total. Then the test checks the end screen and
  nothing else.
- **Check the whole message.** An assert with `in` and only part of a message would also pass if the game showed
  the wrong category, so I compare the whole message with `==` when I know it exactly. I use `in` only when the
  rest of the line belongs to other tests.
- **Run only the test you are working on.** As the group added more tests, a full run got slower. This was
  expected: `PLAYBOOK.md` says each test through the user interface takes about half a second. While working, I
  ran only my own test with `uv run pytest tests/test_characterisation.py::<name of the test>`, and ran all of
  them with `uv run poe check` before committing.

**What went wrong:**
- In my first helper, I passed the list of dice to hold to `hold()` as one value, and called `choose("Chance")`
  instead of using the category passed in. The test showed what was missing, and I fixed it. If I had written
  the test before the helper, as TDD says, I would have found it even sooner.

**Commits:** 8c93064, 613feb5, c98708e, 85f56ff, 7941053, 6028acc, a740e41, 2d27444


## 10 December: wrapping up phase 2

**Phase:** 2

**What I did:**
- Put the tests in the same order as the numbers in our orignal list of tests, so that it is easy to see which tests are
  done and which are missing, and where a new test goes.
- Moved some repeated logic into a helper function, so that the tests are easier to read and new tests are less
  work to write.
- Added checks to the start screen test and the sacrifice test.
- Added the `diary` folder with a diary for each of us.
- While reading `PLAYBOOK.md` again, I noticed that we were supposed to tag the commit with the measurements as
  `before`, and we had forgotten. I put the tag on Julia's commit with `metrics/before.txt` and pushed it. I chose
  that commit because the code in it is still exactly the starter code, so it matches the numbers in the file.
  Later commits had already changed `app.py`, with bug comments and formatting.

**What we decided together, and why:**
- We stopped tracking `.python-version`. It is a local setting, and `uv sync` takes the Python version from
  `pyproject.toml`, so the file does not need to be in the repo.
- We used `# bug` comments at first to mark the bugs we found. While writing the first tests, we learned that
  `xfail` is not only for a test that is expected to fail: it can also mark a test that shows a bug. With
  `strict=True`, the test turns red when the bug is fixed, so it reminds us to update it. When all the bugs are
  fixed in phase 4, there should be no `xfail` tests left.

**Questions for the group:**
- Should we put similar tags on our finished individual work later? That would make it easier to show at the
  seminar.

**Commits:** e39ef28, 52b26b0


## 15 December: unit tests of the rolls in Game

**Phase:** 4

**What I did:**
- Today I wrote 7 unit tests covering the roll mechanics of `Game` in `game.py`:
  - `test_new_game_has_three_rolls_left`
  - `test_each_roll_uses_one_roll`
  - `test_fourth_roll_is_refused`
  - `test_fourth_roll_sets_no_rolls_left_message`
  - `test_message_after_first_roll_says_hold_or_roll_again`
  - `test_message_after_third_roll_says_choose_a_category`
  - `test_rolled_dice_are_between_one_and_six`

**What we decided together, and why:**
- **Split the game section into dice and rules:** Chris and I discussed separating the dice handling from the game rules so our responsibilities are clearer and easier to maintain.
- **Create a fresh `Game()` instance per test instead of sharing a global one:** Reusing a single instance would have introduced a shared state that makes tests depend on an execution order. instantiating `Game()` per test is cheap and keeps tests isolated.
- **Split `test_fourth_roll_is_refused` into two tests:** One test verifies state invariance (rolls and dice unchanged), while a separate test (`test_fourth_roll_sets_no_rolls_left_message`) checks the UI/status message so each test matches what its name promises.

**What I learned:**
- Assigning `dice_before = game.d` only creates a reference alias to the same list, so in order to copy the list I used `list(game.d)` since it was required to compare before-and-after states.
- In Python, `&` is bitwise AND and binds tighter than comparison operators, so `die >= 1 & die <= 6` was evaluating incorrectly. To combine comparisons, the keyword `and` should be used instead, or a chained comparison like `1 <= die <= 6`.
- Test names should strictly reflect everything they assert.

**What went wrong:**
- Making the copy of the `game.d` was wrong since I was not actually making a copy, just pointing to the same state.
- Used the `&` operator for a comparison instead of the correct `and` keyword in Python. This caused the bitwise operation to happen rather than a comparison.

**Commits:** 913ec2d, a64816b, f11c3cf, ae82a7e, cad9639, 5afc1f4, f2fd8b9

## 22 December: characterisation tests for hold in Game

**Phase:** 4

**What I did:**
- Wrote characterisation tests for `Game.hold()` (and how it interacts with `roll()`), all are passing against the current code:
  - `test_hold_before_first_roll_is_refused`
  - `test_hold_before_first_roll_sets_roll_first_message`
  - `test_hold_after_a_roll_holds_the_die`
  - `test_hold_twice_releases_the_die`
  - `test_held_die_keeps_its_value_when_rolling`
  - `test_hold_after_last_roll_is_refused`

**What we decided together, and why:**
- Kept the focus on characterisation tests for `hold()` first so we focus on what the code actually does before we touch anything in the dice/rules split or merge into `dev` with Chris and the group.

**What I learned:**
- Characterisation tests are basically a safety net for existing code—they're supposed to be green right away because they're documenting current behavior, not creating new rules.
- Using `monkeypatch` on `random.randint` makes dice tests way less annoying and easy to control certain outcomes.
- Copying the holds with `list(game.h)` before the action, the same way as `list(game.d)`, means the assert compares against the old state, so it actually proves that nothing changed.

**What went wrong:**
- At first I tried to force a strict red-green cycle with `NotImplementedError` on the `hold()` tests before remembering they were characterisation tests, so I had to change to a green from the start and keep them green against `Game`.

**Commits:** e8d1da7, d92cd44, 49646be, d617b48, 5d16d2a, b85c1e5, 291b0f5

## 23 December: reset tests and random-generator seam in Game

**Phase:** 4

**What I did:**
- Added characterisation/reset tests for `Game`:
  - `test_new_game_resets_dice_holds_and_rolls`
  - `test_scoring_resets_dice_holds_and_rolls_for_next_round`
- Added tests for the random-generator seam on `Game.roll()`:
  - `test_roll_uses_the_given_random_generator` (started red before `roll()` accepted an RNG argument)
  - `test_only_unheld_dice_change_with_a_given_generator`
- Updated `Game.roll(self, rng=random)` so it uses `rng.randint(1, 6)` instead of hardcoding `random.randint`.

**What we decided together, and why:**
- Using an optional `rng=random` lets us keep normal gameplay unchanged while letting tests pass a fake generator instead of relying on global monkeypatching.

**What I learned:**
- A tiny `FakeRng` with an iterator is way clearer for testing held dice—if `roll()` accidentally calls `randint` for held dice, it blows up immediately instead of hiding bugs.
- Keeping `rng=random` as the default means existing callers don't break while we work toward the dice/rules split and `dev` merge.
- pytest hides `print` output from passing tests, so to see what is happening I run the test with `-s`, for example `uv run pytest tests/test_game.py -k scoring_resets -s`, and remove the print before committing.

**What went wrong:**
- `test_roll_uses_the_given_random_generator` failed at first (as expected on red) because `Game.roll()` didn't take a generator parameter yet, and I had to double-check the monkeypatch target path for `score` in the scoring reset test.

**Commits:** 02e97ec, 394d83d, 85c48ca, 18c457e, 127a222, 4cc59ba, c26384e, 3df30b7, 4bea884, 7705eb5


## 27 December: edge-case tests and game-over message in Game

**Phase:** 4

**What I did:**
- Added red-green unit tests for out-of-range indices in `Game.hold()`:
  - `test_hold_with_negative_index_is_refused` (started with `@pytest.mark.xfail`, then added the check)
  - `test_hold_with_index_above_four_is_refused` (added bounds check)
- Added `test_roll_after_last_round_is_refused` (started with `@pytest.mark.xfail`) and moved the `self.turn > 15` check to the top of `Game.roll()`.
- Updated `Game.hold()` to refuse an index when `i < 0 or i >= len(self.h)`, with `"Choose a die from 1 to 5."`.
- Updated `Game.roll()` to set `"The game is over. Press n for a new game."` when `self.turn > 15`.
- Refactored the repeated resetting of `d`, `r`, and `h` across `__init__`, `score_category`, and `new_game` into a helper method so the code is cleaner and less duplicated.

**What we decided together, and why:**
- Refusing invalid hold indices with a short message prevents silent negative indexing bugs (like `-1` toggling the last die) and avoids `IndexError` crashes while letting the player know what happened.
- Checking `self.turn > 15` before `self.r == 0` in `Game.roll()` makes the order easier to read: first if the game is over, then if there are rolls left. It was not what fixed the bug, since the rolls are already back to 3 after the last score. The fix was adding the message.

**What I learned:**
- Using `@pytest.mark.xfail` for the red step makes it easy to document missing behavior before fixing it—and dropping it cleanly confirms the test is green instead of `XPASS`.
- Characterisation tests and new behavior changes should stay in separate commits/tests so it's clear what was existing behavior vs. a bug fix.

**What went wrong:**
- `test_roll_after_last_round_is_refused` was never really red at first. It only checked the dice and the rolls, which already stayed the same, and not the missing message. With `strict=True` pytest reported the pass as a failure (`XPASS`), so it looked red. I added the message assert and redid the RED commit.

**Commits:** 4f2e509, 270f25e, 5d8d466, 4ab8c38, 46901a3, e4d0e17, 0ecc793, 3183935, 3de0889
