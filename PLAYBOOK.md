# Playbook: how the group works

The work goes in seven phases. The first ones are done together and step by step; then the code is split in three
parts and each of you improves your own; at the end you measure again and write the report together. The last phase
is optional.

| Phase | Who | What you end with |
|---|---|---|
| 1. Explore and measure | The whole group | Notes in `REPORT.md`, `metrics/before.txt`, the tag `before` |
| 2. Characterisation tests | The whole group | Tests through the user interface that pin down what the game does |
| 3. Split the code in three parts | The whole group | `scoring`, `game` and `app`, with clear boundaries |
| 4. Improve your part | One part each | Tests, seams, refactorings, bugs fixed test first |
| 5. A new feature with TDD | The group chooses | A feature, its tests first in the history |
| 6. Measure again and report | The whole group | `metrics/after.txt`, the tag `after`, `REPORT.md` |
| 7. Optional: improve the metrics | The group | The tag `extra`, a section in `REPORT.md` |

The group's git history shows how you worked, so commit small and often, with messages that say what changed and
why, and run `uv run poe check` before each commit. Read its result: in a chain like
`uv run poe check | tail && git commit`, the commit runs even when the check fails.

**Keep a diary.** After each work session, write a few lines each in `diary/<your name>.md` in the group's repo,
and commit them with the work: the date, what you did, what you decided together and why, what went wrong, and the
commits it is in. A file each keeps the diaries out of each other's way. The diary is what `REPORT.md` and the
seminar are written from, and it is your material for the chapter on teamwork in your report in Assignment 3,
written weeks later, when the details are gone.

## Working in one repo

Agree early on how you work: how often you meet, how you review each other's code, and, in phase 3, the boundaries
between the parts. Commit with your own git name and email (`git config user.name` and `user.email`), so the
history shows who did what. If the group does not work, talk about it early, and contact the teacher if you cannot
solve it yourselves.

You all push to the group's repo, set up as in [`README.md`](README.md). Pull before you start, every time:

```bash
git switch main
git pull
```

**Phases 1–3, together.** You work on the same code, so take turns: one of you at the keyboard while the others
read along and suggest, or one small piece each, pushed as soon as it works. Push often, so the others build on it.

**Phases 4 and 5, a branch each.** Each of you works on a *feature branch* of your own, such as `scoring`, and pushes
it to the group's repo:

```bash
git switch -c scoring
git push -u origin scoring
```

When a piece of work is done, open a *merge request* (GitLab) or *pull request* (GitHub) to merge the branch into
`main`. Another member reviews it: reads the changes, runs `uv run poe check`, and comments. Then merge it, and
everyone pulls `main`. Keep the branches short-lived, merge a few times during the phase, not once at the end, and
bring `main` into your branch when it has moved on: `git pull --no-edit origin main`.

**Merge, do not squash.** GitLab and GitHub can *squash* a merge request into one commit. That throws away your
history, the red tests committed before the code among them, and the history is how the teacher sees that you
worked test first. Leave *Squash commits* unticked on GitLab, and choose *Create a merge commit* on GitHub.

**Keep `main` green.** Merge only what passes `uv run poe check`: a broken `main` stops the whole group.

If two branches change the same lines, Git stops with a *merge conflict* and marks the place in the file with
`<<<<<<<`, `=======` and `>>>>>>>`. Edit the file to what it should be, remove the markers, `git add` it and
`git commit`. Separate files per part, as in phase 3, keep conflicts few.

## 1. Explore and measure

Set up the repo as in [`README.md`](README.md), and play a few games each.

Then play like a tester. Try what a player should not do, or might: score before you roll, hold after the last roll,
choose the same category twice, aim for exactly 63 in the upper section. Compare the points with the rules in the
README. Write down what you find, but **do not fix anything yet**: a bug fix changes the behaviour, and comes later,
with a test that shows the bug first.

Read `src/yatzy/app.py` together, and note in `REPORT.md`, under *What we found*:

- **The layers.** Four things are mixed in one class: the scoring rules, the dice, the state of the game (rolls, held
  dice, the scorecard, the bonus) and the user interface. Where in the code is each one? Which methods do more than
  one of them?
- **The smells,** with the line. Describe them in your own words now, and add their names later, when you know them.
- **What makes it hard to test,** and how a test could get around it today. A first guess is enough; come back to it
  when you start on the tests.
- **The bugs** you found, by playing and by reading.

Measure the code as you got it, and mark the commit with a tag:

```bash
mkdir -p metrics
{ uv run poe metrics; uv run poe lint; uv run poe coverage; } > metrics/before.txt 2>&1
git add metrics/before.txt REPORT.md
git commit -m "What we found, and the measurements before we change anything"
git tag before
git push
git push origin before
```

## 2. Characterisation tests

Before you change the code, pin down what it does, through the user interface, the only way into it today.
`tests/helper.py` plays the game for you: the README shows how, and `tests/test_characterisation.py` has a first
test to copy.

Write the tests together, or share out the areas: rolling and holding, each scoring category, the messages when a
move is refused, the bonus, a whole game to the end screen. A test of a bug pins down the bug: it asserts what the
code does, not what it should do, and says so in a comment. You change that test when you fix the bug.

Check with `uv run poe coverage` what is not covered yet, and check that the tests test something: change a number
in the code, see a test go red, and undo the change. You do not need 100 %: some lines in the code cannot be reached,
and that is worth a note too.

The helper returns what the screen shows: the scorecard, the dice and which are held, the messages, and the end
screen. It is yours: if a test needs to see more, extend `helper.py`.

Tests through the user interface are slow, about half a second each, and a full run soon takes a minute. While you
work, run only the tests you are working on, and stop at the first failure; run them all, with `uv run poe check`,
before you commit:

```bash
uv run pytest tests/test_characterisation.py -x       # one file, stop at the first failure
uv run pytest -k "pair" -x                            # the tests whose names contain "pair"
uv run pytest -n auto                                 # all tests, on all the cores of your computer
```

You are done when you dare to move the code around: the scoring of every category, and the flow of a round and of a
game, are pinned down.

## 3. Split the code in three parts

All the code is in one file today, `src/yatzy/app.py`. Split it into three files, one per part, in the same
package:

```
src/yatzy/
├── scoring.py    new: the rules
├── game.py       new: a game without a user interface
├── app.py        what is left of today's file: the user interface
├── yatzy.tcss    the look, as it is
└── __main__.py   starts the game, as it is
```

Agree, together, on what goes in each file, and on the boundaries between them: the names of the functions and
classes, and the data they pass. Write the boundaries down in `REPORT.md`.

1. **`scoring.py`**: the rules. Given a category and five dice, how many points? And the bonus. Pure functions, with no
   state, no dice and no Textual.
2. **`game.py`**: a game of Yatzy without any user interface. The dice and the rolls, the held dice, the scorecard, the
   rounds, the sums and the bonus, and the rules for what a player may do and when.
3. **`app.py`**: the user interface, in Textual. It shows the game and passes the player's keys on to it, and does no
   counting or deciding of its own.

In phase 4 each of you owns one part. A group of two splits the third part between you, or does it together; in a
group of four, two of you share one part.

Do the split as refactorings, in small steps with the tests green, and commit after each step: move the code first,
as it is, and improve it in phase 4. A good order:

1. Move `calc` to `scoring.py` as a function, `score(category, dice)`, with the list of categories, and let `app.py`
   import it.
2. Create a class `Game` in `game.py` and move the state into it (`self.d`, `self.h`, `self.r`, `self.sc`,
   `self.turn`), so that the app has one `self.game`. Then move the code that changes the state, one method at a
   time: the roll, the hold, the score, the sums and the bonus.
3. What is left in `app.py` shows the game and passes the keys on.

`app.py` imports from `game.py`, and `game.py` from `scoring.py`, never the other way round: the rules know nothing of
the game, and the game nothing of Textual. The split is itself a big seam: once the rules and the game are out of
`app.py`, they can be tested without the user interface.

Moving code, extracting a function, renaming and deleting dead code are fine now; fixing a bug, changing what the game
does or opening the smaller seams, such as passing in the random generator, waits until phase 4. The characterisation
tests keep working as long as the rows of the scorecard and the ids in `helper.py` stay the same.

The messages to the player are part of what the tests pin down. In this phase they may stay where they are, or move
with the code that decides them; how the game tells the user interface that a move is refused is a boundary you can
improve in phase 4. Which row of the scorecard is which category is the user interface's business: it is layout.

## 4. Improve your part

Each of you takes one part, and improves it: you write its tests, open its seams, refactor it and fix its bugs. That
way everyone writes both tests and code, and you do not change the same file at the same time. In a group of two,
share the third part, or do it together; in a group of four, two of you share one part, for example `scoring`, with
a branch each for different categories. Who did what shows in the history, and you say it in `REPORT.md`.

Talk to each other when a boundary has to change: it is the others' code that calls yours.

**`scoring`.** The bugs are here.

- Test each category on its own, without the user interface: `pytest.mark.parametrize` gives a table of dice and
  points, one row per case. Think of the edge cases: two pairs of the same face, five of a kind, a straight with a
  duplicate.
- Fix each bug as a change of its own: a test that shows it, red, then the fix, green. To commit the red test while
  `check` stays green, mark it `@pytest.mark.xfail(strict=True, reason="bug: ...")`: pytest expects it to fail, and
  fails if it passes. The fix removes the mark, in the next commit.
- The characterisation tests that pinned the bug change with the fix. A fix can move more than one test: a whole game
  sums every category, so its total and the verdict change too. Read each test that turns red, and make sure it is the
  fix that moved it, before you change the expected value.
- The smells: duplicated code, magic numbers, a long chain of `if`. What is the structure behind the rules?

**`game`.** The state and the dice.

- The dice come from `random`: give the game its random generator from outside, so that a test decides the
  dice. Let it take the `random` module itself by default (not a `random.Random()`): the helper replaces
  `random.randint` in that module, so its dice keep working.
- A test of the sums and the bonus does not need to play 15 rounds: let a test start a game from a given scorecard.
- Test the rules of a round without Textual: three rolls, held dice stay, a category is used once, the game ends
  after 15 rounds, the sums and the bonus.
- Which data belongs to the game, and which methods change it? How does the user interface learn that a move is not
  allowed?

**`app`.** The user interface.

- Make it thin: it asks the game, and shows the answer. Every calculation or rule of the game left in it is a
  candidate to move; the layout (which row is which category, colours, texts on the screen) belongs here.
- The characterisation tests through `helper.py` are its tests. Keep them green, and add what the new code needs.
- The look is fine: keep it. Small widgets of your own (a die, the end screen) can make the code easier to read,
  and they may get a file of their own, for example `widgets.py` next to `app.py`. The part is still `app`.
- Check the `# noqa` comments: each one turns off a rule of the linter. Remove the reason, for example by splitting
  a long method, and then the comment; removing only the comment makes `check` fail.
- Constants the user interface shows (15 rounds, 3 rolls, the bonus limit 63) belong to the rules: agree with the
  others where they live, and import them, rather than writing them again.

## 5. A new feature with TDD

Add a feature the game does not have, test first: a failing test, the code that makes it pass, a refactoring, and so
on. The history shows red, green, refactor. Choose something the group finds fun, of a size that fits. Some ideas:

- Undo the last score, before the next roll.
- A highscore list, kept in a file between games.
- Two or more players, taking turns.
- A hint: which category gives the most points now.
- Statistics for the game: the number of Yatzys, the average score per round.
- Maxi Yatzy: six dice, more categories.

Most features start in `game` or `scoring`, where they are easy to test, and end with a key or a widget in `app`.

- Commit the red test as in phase 4, with `@pytest.mark.xfail(strict=True)`, and remove the mark in the commit that
  makes it pass.
- A test that only checks that nothing changed ("the hint uses no roll") passes before the feature exists, so it is
  not red: pair it with an assert on what the feature does.
- A new key goes in the footer through `BINDINGS`; write it in the report too.

## 6. Measure again and report

Measure the code the same way as in phase 1, and tag the commit:

```bash
{ uv run poe metrics; uv run poe lint; uv run poe coverage; } > metrics/after.txt 2>&1
git add metrics/after.txt REPORT.md
git commit -m "Measurements after our work"
git tag after
git push
git push origin after
```

More lines of code after is not worse in itself: compare the worst function, the number over the limits, and
the size per function. The number of tests is in the summary line of pytest, in the coverage part.

Then write `REPORT.md` together, from your notes, your diaries, the measurements and the history. It is 1–2 pages, and
it is what you present at the seminar. Read it through as a whole: the notes from phase 1 describe the code before, and
each of you checks that what is written about your part is still true.

## 7. Optional: improve the metrics

When the work is tagged `after`, you may go on and try to improve the numbers further: complexity, maintainability,
coverage, or something you choose to measure. Tag the result `extra`, and write in its own section of `REPORT.md`
what you did, how the numbers changed, and whether the code got better or only the numbers did: Goodhart's
law is a good starting point. This phase does not affect the grade, but it is good material for the
seminar and for Assignment 3.

## What is needed to pass

- The game still works, and `uv run poe check` passes, without rules turned off for no reason (`# noqa`).
- The code is split into `scoring`, `game` and `app`, with the rules and the game testable without the user
  interface.
- The tests pin down what the game does: unit tests of `scoring` and `game`, and characterisation tests through the
  user interface. Together they cover at least about 80 % of the code.
- The bugs you found are fixed, each with a test that showed the bug first.
- The new feature is built test first, visibly so in the history: red, green, refactor.
- The history has small commits with messages that say what changed and why, with the tests green after each one.
- `metrics/before.txt` and `metrics/after.txt` are measured at the tags `before` and `after`, both pushed.
- `REPORT.md` is filled in: what you found, how you worked, the numbers before and after, the new feature, and what
  you take with you.
- Every member has a part and commits of their own, and takes part in the presentation and the discussion at the
  seminar.

## The seminar

Be done before the seminar: the work is tagged `after`, and `REPORT.md` is written. You present from it, and the
other groups ask about it. The hand-in comes a few days after the seminar, which gives you time to go through the
list below and submit, not to do the work.

Each group presents its findings in 3–5 minutes, from `REPORT.md`: what you found, what you changed, how the tests
made it safe, the new feature, and the numbers. Show code and tests where they help.

While the other groups in your block present, note one or two questions or comments for each of them: what was
good, what could have been done differently, why they chose as they did. The block ends with a discussion where you
ask them.

## Before you hand in

- `uv run poe check` passes on the default branch.
- The tags `before` and `after` (and `extra`, if you did phase 7) are pushed.
- `REPORT.md` is filled in, with every member and their part.
- The repo can be read by the teacher.
