# Yatzy

Yatzy in the terminal, for one player, built with [Textual](https://textual.textualize.io/). It is the code base
for Assignment 2 in DA214A Methods for Sustainable Programming at Kristianstad University (HKR).

The game looks good and plays well. The code behind it does not: it was written in a hurry, it has no tests worth the
name, and it has bugs. Your group puts it under test, takes it apart, improves it and measures what changed. How,
step by step, is in [`PLAYBOOK.md`](PLAYBOOK.md). What you found and did goes in [`REPORT.md`](REPORT.md).

This file tells you how to run the code and the tools. Keep it true: when you add a key or a module, add it here.

## Get the code

One member of the group clones this repo and makes it the group's own, with a new remote on GitLab, GitHub or
another git host. Create an **empty** project there (no README), then:

```bash
git clone https://gitlab.com/mikael-roos/clean-code/yatzy.git yatzy
cd yatzy
git remote rename origin upstream
git remote add origin <the url of your group's empty project>
git push -u origin main
```

Give the other members write access to the project: the role *Maintainer* on GitLab, *collaborator* on
GitHub. They clone the group's repo, not this one:

```bash
git clone <the url of your group's project> yatzy
```

The group's repo must be readable by the teacher: make it public, or give the teacher access.

## Install and play

You need [uv](https://docs.astral.sh/uv/). In the root of the repo:

```bash
uv sync
uv run poe play
```

A terminal at least 100 characters wide and 30 lines high shows the whole game.

| Key | What it does |
|---|---|
| space | Roll the dice that are not held (three rolls per round) |
| 1–5 | Hold or release a die, numbered from the left |
| ↑ ↓ | Move in the scorecard |
| enter | Score the dice in the category under the cursor |
| n | New game |
| q | Quit |

The rules are Scandinavian Yatzy, with 15 categories:

- **Ones to Sixes**, the upper section: the sum of the dice with that face. 63 or more in the upper section gives a
  bonus of 50.
- **One pair**: the sum of the two dice of the highest pair. **Two pairs**: two pairs of different faces, the sum of
  the four dice. **Three of a kind** and **Four of a kind**: the sum of the three or four dice of the same face.
- **Small straight**, 1-2-3-4-5, gives 15, and **Large straight**, 2-3-4-5-6, gives 20.
- **Full house**: three of one face and two of another, the sum of all five dice.
- **Chance**: the sum of all five dice. **Yatzy**: five of a kind gives 50.

A combination that does not fit gives 0. Three of a kind and a pair (6-6-6-2-2) fit Two pairs, Three of a kind and
Full house. The *Possible* column shows what the dice would give in each open category.

## The tools

Everything runs through `uv run poe`, which lists the tasks when you run it without a name:

| Command | What it does |
|---|---|
| `uv run poe play` | Play the game |
| `uv run poe test` | Run the tests |
| `uv run poe coverage` | Run the tests and show the coverage, line by line |
| `uv run poe lint` | Find errors and code smells with ruff |
| `uv run poe format` | Format all the code with ruff |
| `uv run poe fix` | Fix what ruff can, then format |
| `uv run poe check` | Lint, format check and tests: run it before each commit |
| `uv run poe metrics` | Measure the code: complexity (radon, complexipy), maintainability and size |

The settings of every tool are in `pyproject.toml`. Ruff allows lines of 100 characters and a cyclomatic complexity
of 10 per function. When `check` fails on the order of the imports or on the formatting, `uv run poe fix` sorts it
out; read what it changed before you commit.

Tests through the user interface are slow. `PLAYBOOK.md`, phase 2, shows how to run only some of them while you
work.

## What is where

The repo as you get it. Phase 3 of the playbook splits `app.py` into three files: `scoring.py`, `game.py` and
`app.py`.

| Path | What |
|---|---|
| `src/yatzy/app.py` | The whole game: the scoring, the dice, the state and the user interface |
| `src/yatzy/yatzy.tcss` | The look of the game, in Textual's CSS |
| `src/yatzy/__main__.py` | Starts the game: `python -m yatzy` |
| `tests/helper.py` | A helper that plays the game through its user interface, for the tests |
| `tests/test_characterisation.py` | A first characterisation test, an example to build on |
| `PLAYBOOK.md` | The phases of the work |
| `REPORT.md` | The group's report |

### The test helper

`tests/helper.py` gives the tests a fixture, `play`, that starts the game with Textual's `Pilot`, presses keys and
returns what the screen shows. The dice are given by the test:

```python
from helper import choose, hold, roll


def test_held_dice_stay_on_the_next_roll(play):
    screen = play([1, 2, 3, 4, 5, 6, 6, 6], roll() + hold(1, 2) + roll() + choose("Chance"))

    assert screen.scores["Chance"] == "21"
```

`screen` has the Score and Possible columns of the scorecard (`screen.scores`, `screen.possible`, by row name), the
dice and which are held (`screen.dice`, `screen.held`), the round line (`screen.info`), the message to the player
(`screen.status`) and, when the game is over, the end screen (`screen.final`, `screen.details`, `screen.verdict`).
The docstrings in `helper.py` say more.

Each roll takes one value from the list of dice for each die that is not held: five for the first roll of a round,
three when two dice are held. If the list runs out, the test fails with *the test gave too few dice*.

The helper knows the game only by what a player sees: the names of the rows (the scorecard's row keys) and its
column keys `score` and `possible`, and the ids of a few widgets
(`#scorecard`, `#die0` to `#die4`, `#info`, `#status`, and the end screen `#end` with `#final`, `#details` and
`#verdict`). Keep those when you change the code, and
the tests that use the helper keep working through every refactoring.
