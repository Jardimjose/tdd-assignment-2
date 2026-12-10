# Assignment 2: *Group 15*

<!--
The group's report: 1–2 pages, in your own words. Keep the headings, and replace each comment with your text.
Write as you go: notes from each phase are much easier to turn into a report than memory. PLAYBOOK.md says what
each phase asks you to note down.
-->

| Member | Part |
|---|---|
| *Busisiwe Beatrice Nako* | *app* |
| *Chrispine Ochieng Otiato* | *game part _* |
| *Jose Jardim* | *game part _*|
| *Julia Da Silva Xavier*| *Scoring*|

## What we found

<!--
Phase 1. The code as you got it: the four layers (scoring, dice, state, user interface) and where in the code each
one is, the smells you found (by name, with the line), what makes the code hard to test, and
the bugs you found by playing and by reading.
-->
### Phase 1 findings

### 1. The Four Layers in `app.py`

| Layer | Where it lives in `app.py` |
| :--- | :--- |
| **Scoring** | `cats` (lines 13–29), `calc` (lines 174–218), bonus/total math in `action_score` (lines 253–263) and `show` (lines 288–308), `old_bonus` (lines 320–324) |
| **Dice** | `faces` (lines 32–40), dice fields `d`, `h`, `r` in `__init__` (lines 99–101) and `new_game` (lines 136–138), `action_roll` (lines 148–162), `action_hold` (lines 164–172) |
| **State** | `sc`, `turn`, `msg` in `__init__` (lines 102–104) and `new_game` (lines 139–141), turn tracking and game-over check in `action_score` (lines 244–263) |
| **User Interface** | `EndScreen` (lines 43–80), `BINDINGS` (lines 87–96), `compose` (lines 106–113), `on_mount` (lines 115–133), `show` (lines 268–318) |

**Where the layers mix:**
* **`action_score` (lines 220–263):** Reads the currently selected table row from the UI, validates the rolls and continues the turn, calculates points, updates the status text, and triggers the`EndScreen` when the game is over.  These are a combination of state, ui and scoring. 
* **`show` (lines 268–318):** Renders the 5 dice and table cells in the UI while also summing both upper and total scores as well as checking the 63-point bonus.
* **`action_roll` & `action_hold` (lines 148–172):** Update the dice and remaining rolls while writing user messages into `self.msg`.

---

### 2. Code Smells

* **Unused method (line 320):** `old_bonus` is never called anywhere in the game, We concluded that it could be left over code that was not removed.
* **Repeated logic:** Game reset method duplicates `__init__`, and  the bonus total calculation is written twice across the  `action_score` and `show` methods.
* **Repetitive if/elif branching in calc:** The `calc` repeats almost identical checks for all upper scoring like `"Ones"` through `"Sixes"` and loops across the pair/kind categories.
* **Overwhelming methods:** `calc`, `action_score`, and `show` each handle too many jobs at the same time. After some digging we also noticed that the use of `# noqa: C901` to suppress complexity warnings.
* **Unexplained numbers in logic:** Values like `15`, `3`, `63`, `50`, and `17` appear directly in conditions instead of being named constants makng it hard to understand what the values are doing.

---

### 3. Why It Is Hard to Test (and How to Work Around It)

* **UI coupling:** Some of the game actions call `self.query_one(...)` and `self.push_screen(...)` directly, so rules cannot run without the Textual `App` instance and mounted widgets.
* **Uncontrolled randomness:** `action_roll` calls `random.randint(1, 6)` directly rather than taking a random generator or dice values as input.
* **Mixed state and text:** Methods store both UI feedback strings in `self.msg` alongside game state which makes it hard and confusing to test.

---

### 4. Bugs Found

* **One pair (`calc`, lines 189–193):** With dice `[2, 2, 6, 6, 1]`, `One pair` gives `4` instead of `12` because the loop counts up (`1` to `6`) and returns the lowest pair first instead of the highest.
* **Two pairs (`calc`, lines 195–202):** With dice `[4, 4, 4, 4, 2]`, `Two pairs` gives `16` instead of `0` because `if n[v] >= 4` counts four of a kind as two separate pairs.
* **Full house (`calc`, lines 213–215):** With dice `[5, 5, 5, 5, 5]`, `Full house` gives `25` instead of `0` because `or 5 in n` allows five of a kind to count as a full house.
* **Upper bonus (`action_score`, line 260 & `show`, line 297):** Reaching an upper score of `63` gives `0` bonus instead of `50` because both checks use `u > 63` instead of `u >= 63` (and `old_bonus` on line 320 is never called).
* **Quit key on end screen (`EndScreen`, lines 46–50):** Pressing `q` at the end of the game does not quit the app because `EndScreen` defines `Binding("q", "quit", "Quit")` without an `action_quit` method on the screen (and `App` handles quit rather than `EndScreen`).
* **Unconfirmed reset (`YatzyApp`, lines 94 & 135–143):** Pressing `n` at any point immediately calls `new_game()` and wipes progress without asking for confirmation.
* **Wrong status message on non-category row (`action_score`, lines 226–229):** Selecting a non-category row such as `Bonus` shows a message telling the player to choose a category even when the game is at the rolling stage.


## How we worked

<!--
Phases 2–4, in short: the characterisation tests, how you split the code into three parts and what the boundaries
between them are (the names of the functions and the data they pass), and what each of you did with your part.
Refer to commits where it helps. Say which bugs you fixed, and how the test came first.
-->

### Phase 2: Test Implementation & Workflow

#### Overview & Coverage
In Phase 2, we put together a list of 20 characterization tests (22 test functions in the end, 60 test cases with the parametrized ones) to make sure we covered all the existing code. After implementing them and running `uv run poe coverage`, we hit around **94% coverage**, which we felt was pretty good, though there are still a few lines that showed was not covered.

To make sure everyone in the group got an experience writing tests, we split the work evenly so each person wrote roughly five tests. We also used a local `TEST-PLAN.md` file (added to `.gitignore` so it wouldn't clutter the actual repo) to keep track of who was doing what.

#### Git Workflow & Collaboration
* **Working on Main:** We decided to all commit directly to the `main` branch instead of creating separate feature branches, thinking it would be simpler before splitting off later. However, because we were often editing similar lines of code at the same time, this ended up causing quite a few merge conflicts.
* **Resolving Conflicts:** We worked through the conflicts together by reviewing what needed to be kept, added, or removed. At one point, a merge conflict accidentally caused a few duplicated tests, which we caught and cleaned up.
* **Atomic Commits:** To stay safe, we tried to put every single test into its own individual commit. That way, if anything broke, it would be easy to revert just that specific test without messing up the rest of the work.

#### Key Takeaways & Surprises
* **Finding Bugs with `xfail`:** One of the biggest surprises was how many bugs were already hiding in the codebase. When we wrote certain tests and saw them fail, we realized the code itself was actually buggy. Using `xfail` turned out to be really helpful for flagging these bugs without breaking our tests
* **Confusing variable names** We also found it really hard to understand the code, it took a lot of time to figure out what the variables were doing or what they implied.
* **Helper Functions:** We wrote a few helper functions to reduce the repetitive code across the tests. There's definitely room to add more helpers to clean things up even further, which we plan to look into during Phases 3 and 4.

#### What We Would Do Differently
Looking back, there are two main things we'd change for next time:
1. **Use Separate Branches:** Merging everything straight into `main` got pretty messy. Splitting up the work onto separate branches from the start would have saved us a lot of headache with merge conflicts.
2. **Modularize Test Files:** Right now, all of our tests are dumped into a single `tests/test_characterisation.py` file, which makes it a bit hard to navigate. Splitting them up into separate, clearly named files—like `test_score.py`, `test_game.py`, and `test_ui.py`—would make it much easier to track what each test is actually doing.


### Phase 3: Spliting the code

#### Team Split & Coordination
* **Collaborative Restructuring:** All four group members participated directly in splitting the codebase rather than having one person have to do it on their own, everyone had Hands-on involvement which ensured everyone gained a clear understanding of the core logic before splitting into individual branches for future work, while preventing anyone from feeling left out of architectural decisions. Jose moved `calc` to `scoring.py` (`bc2ee16`), Julia created the class `Game` in `game.py` (`c400756`), Chrispine moved `score_category` and connected `app.py` to it (`54f12dc`), and Beatrice fixed the errors so that the game ran again (`df1ec0e`).

---

#### Module Boundaries

Before there were no boundaries and made it a lot harder to find and test certain parts of the code. Alot of those issues still remain at this point but the code split has created some boundaries which will help much more later.

| Part | Offers (in → out) | Uses from the others | Does not know about |
| :--- | :--- | :--- | :--- |
| **`scoring.py`** | `cats`: the 15 category names in scorecard order. `score(category, dice)`: a category name and a list of 5 dice → the points as an `int`. | nothing | the game, rounds, rolls, Textual |
| **`game.py`** | `new_game()`, `roll()`, `hold(i)` (`i` = 0–4), `score_category(c)` → `True` if scored, `False` if refused, `possible_score(c)` → `int`, or `None` before the first roll, `totals()` → `(total, upper, bonus)`. State: `d`, `h`, `r`, `sc`, `turn`, `msg`. | `score`, `cats` | Textual, rows, widgets |
| **`app.py`** | The Textual user interface: maps cursor rows to categories, refuses the rows Sum, Bonus and Total, draws the dice and the scorecard, shows the end screen. | `Game` (its methods, and reads `d`, `h`, `r`, `sc`, `turn`, `msg` directly), `cats` | |

The imports go one way: `app.py` → `game.py` → `scoring.py`.

---

#### What Went Wrong & Lessons Learned
* **Immediate Test Failures (57/57 Red):** The initial set of commits failed all 57 tests. While we did expect it during a structural move, the lack of smaller, incremental commits made it much harder to isolate issues or safely revert specific changes should we needed it. 
* **Commit size and mistakes:** We recognized mid-refactor that our changes were too large to commit cleanly. Though a group memeber did highlight this during the code split we felt that we were "too far gone" to fix it at that point but made notes to avoid it in the future. The group felt it was a well learnt practical lesson of *WHY* not to do it that way. 

---

## The numbers before and after

<!--
Phase 6. The measurements at the tags before and after (and extra, if you did phase 7), in a table: cyclomatic and
cognitive complexity (the average, and the worst function), maintainability index, lines of code, number of
functions, number of tests and coverage. Say how to repeat them: the tags and the command. Then say what the numbers
show, and what they do not.
-->

| Measure | `before` | `after` |
|---|---|---|
| | | |

## The new feature

<!-- Phase 5. What it does, why you chose it, and how TDD went: the first test, and what the tests drove. -->

## Extra improvement (optional)

<!--
Phase 7, if you did it. What you changed to improve the metrics further, the numbers at the tag extra, and whether
the code got better or only the numbers did. Delete this section if you did not do phase 7.
-->

## What we take with us

<!-- What you learned as a group: what worked, what you would do differently, and what surprised you. -->
