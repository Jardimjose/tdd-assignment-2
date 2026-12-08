"""Characterisation tests: what the game does today, bugs and all, through its user interface."""

from helper import ROWS, choose, roll


def test_start_screen(play):
    expected_status = "Press space to roll the dice."

    expected_rows = {row: "" for row in ROWS}
    # Set the Sum and Total values to 0
    expected_rows["Sum"] = "0"
    expected_rows["Total"] = "0"

    screen = play([], [])
    print(screen)
    assert "Round 1 of 15" in screen.info
    assert expected_status == screen.status
    assert screen.scores == expected_rows  # test all ROWS at the start of the game.
    assert screen.dice == [0, 0, 0, 0, 0]  # Tests if all dice is not rolled at atart
    assert screen.held == [False, False, False, False, False]  # Tests if no dice is held at start.

def test_a_roll_scored_as_chance(play):
    screen = play([1, 2, 3, 4, 5], roll() + choose("Chance"))

    assert screen.scores["Chance"] == "15"
    assert screen.scores["Total"] == "15"
    assert screen.status == "Chance: 15 points."
    assert "Round 2 of 15" in screen.info


# This function checks whether the bonus is awarded
# when the upper section's (ones-sixes) sum accumulates 63 points.
def test_bonus_at_exactly_63(play):
    screen = play(
        [1, 1, 1, 2, 6, 2, 2, 2, 3, 1, 3, 3, 3, 2, 5, 4, 4, 4, 5, 3, 5, 5, 5, 4, 2, 6, 6, 6, 3, 4],
        roll()
        + choose("Ones")
        + roll()
        + choose("Twos")
        + roll()
        + choose("Threes")
        + roll()
        + choose("Fours")
        + roll()
        + choose("Fives")
        + roll()
        + choose("Sixes"),
    )

    assert screen.scores["Sum"] == "63"
    assert screen.scores["Bonus"] == ""  # bonus not awarded


