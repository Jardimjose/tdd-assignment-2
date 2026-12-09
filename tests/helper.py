"""Play the game through its user interface, for characterisation tests.

The helper drives the app with Textual's Pilot, the way a player does with the keyboard, and
gives the test what the screen shows. It knows the game only by what a player sees: the rows of
the scorecard, the dice as they are drawn, and the ids of a few widgets (#scorecard, #die0 to
#die4, #info, #status, and the end screen #end with #final, #details and #verdict). Keep those
when you refactor, and the tests that use the helper keep working.

The helper is yours: extend it when your tests need to see more of the screen.
"""

import asyncio
from dataclasses import dataclass

import pytest
from textual.widgets import DataTable, Static

from yatzy.app import YatzyApp

# The rows of the scorecard, top to bottom, as the player sees them.
ROWS = [
    "Ones",
    "Twos",
    "Threes",
    "Fours",
    "Fives",
    "Sixes",
    "Sum",
    "Bonus",
    "One pair",
    "Two pairs",
    "Three of a kind",
    "Four of a kind",
    "Small straight",
    "Large straight",
    "Full house",
    "Chance",
    "Yatzy",
    "Total",
]

# The rows a player can score in, top to bottom: ROWS without Sum, Bonus and Total.
CATEGORIES = [
    "Ones",
    "Twos",
    "Threes",
    "Fours",
    "Fives",
    "Sixes",
    "One pair",
    "Two pairs",
    "Three of a kind",
    "Four of a kind",
    "Small straight",
    "Large straight",
    "Full house",
    "Chance",
    "Yatzy",
]


def empty_scorecard() -> dict[str, str]:
    """Return the Score column of a scorecard with nothing scored yet."""
    expected_rows = {row: "" for row in ROWS}  # empty scorecard rows
    expected_rows["Sum"] = "0"
    expected_rows["Total"] = "0"
    return expected_rows


# The parts of the end screen the helper reads, by id.
END = ["final", "details", "verdict"]


@dataclass
class Screen:
    """What the screen shows when the keys have been pressed."""

    scores: dict[str, str]  # the Score column, by row: {"Chance": "15", "Yatzy": "", ...}
    possible: dict[str, str]  # the Possible column, by row
    dice: list[int]  # the five dice, left to right; 0 before the first roll of a round
    held: list[bool]  # which of the dice are held
    info: str  # the line with the round and the rolls left
    status: str  # the message to the player
    final: str | None = None  # the end screen: the final score, or None while the game goes on
    details: str | None = None  # the end screen: the upper section and the bonus
    verdict: str | None = None  # the end screen: what the game says about the score


def roll() -> list[str]:
    """Return the key that rolls the dice."""
    return ["space"]


def hold(*dice: int) -> list[str]:
    """Return the keys that hold (or release) dice, numbered 1-5 from the left."""
    return [str(die) for die in dice]


def choose(category: str) -> list[str]:
    """Return the keys that score the dice in a category: move to its row, then enter.

    Moving the cursor key by key is slow in a test, so the helper moves it straight to the row,
    as the arrow keys would.
    """
    return [f"row:{category}", "enter"]


@pytest.fixture
def play(monkeypatch):
    """Return a function that plays with the given dice and keys, and returns the screen.

    The dice are the values random.randint returns, one per die rolled, in order: a roll with
    no dice held takes five values, a roll with two dice held takes three.
    """

    def run(dice: list[int], keys: list[str]) -> Screen:
        values = iter(dice)

        def randint(low: int, high: int) -> int:
            value = next(values, None)
            if value is None:
                raise AssertionError(f"the test gave too few dice: {len(dice)} were used up")
            return value

        monkeypatch.setattr("random.randint", randint)
        return asyncio.run(_drive(keys))

    return run


async def _drive(keys: list[str]) -> Screen:
    """Start the app, press the keys, and read the screen before the app closes."""
    app = YatzyApp()
    async with app.run_test(size=(100, 30)) as pilot:
        table = app.query_one("#scorecard", DataTable)
        for key in keys:
            if key.startswith("row:"):
                table.move_cursor(row=ROWS.index(key.removeprefix("row:")), animate=False)
            else:
                await pilot.press(key)
        await pilot.pause()
        dice = [str(app.query_one(f"#die{i}", Static).content) for i in range(5)]
        screen = Screen(
            scores={row: str(table.get_cell(row, "score")) for row in ROWS},
            possible={row: str(table.get_cell(row, "possible")) for row in ROWS},
            dice=[die.count("●") for die in dice],  # a die shows its value as pips
            held=["HELD" in die for die in dice],
            info=str(app.query_one("#info", Static).content),
            status=str(app.query_one("#status", Static).content),
        )
        if app.screen.id == "end":
            for key in END:
                setattr(screen, key, str(app.screen.query_one(f"#{key}", Static).content))
        return screen


def rolls_three_times() -> list[str]:
    """Return the keys that roll the dice three times."""
    return roll() * 3


def roll_hold_reroll_and_score(dice_to_hold: list[int], category: str) -> list[str]:
    """Return the keys that roll, hold the given dice, roll again, and score in a category."""
    return roll() + hold(*dice_to_hold) + roll() + choose(category)


def play_whole_game() -> list[str]:
    """Return the keys that play a whole game: one roll and a score in each category, in order."""
    keys = []

    for category in CATEGORIES:
        keys += roll() + choose(category)  # += adds the keys one by one, so the list stays flat

    return keys
