"""Characterisation tests: what the game does today, bugs and all, through its user interface."""

from helper import choose, roll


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
