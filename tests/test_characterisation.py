"""Characterisation tests: what the game does today, bugs and all, through its user interface."""

from helper import choose, roll


def test_a_roll_scored_as_chance(play):
    screen = play([1, 2, 3, 4, 5], roll() + choose("Chance"))

    assert screen.scores["Chance"] == "15"
    assert screen.scores["Total"] == "15"
    assert screen.status == "Chance: 15 points."
    assert "Round 2 of 15" in screen.info
