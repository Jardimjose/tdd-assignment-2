import pytest

from helper import CATEGORIES, choose, play_whole_game, roll
from yatzy.game import Game


def test_end_of_game(play):
    """Test that game over is displayed after 15 rounds are complete"""
    dice = [1, 2, 3, 4, 5] * 15
    keys = play_whole_game()
    screen = play(dice, keys)

    assert screen.info == "Game over"


def test_possible_column_cleared_after_scoring(play):
    """Test that all possible scores are cleared when a category is scored and a new
    a new round starts"""
    keys = roll() + choose("Chance")
    dice = [1, 3, 2, 5, 4]
    screen = play(dice, keys)

    assert all(screen.possible[category] == "" for category in CATEGORIES)


def test_bonus_cleared_by_new_game(play):
    """Tests that the earned bonus is cleared when starting a new game"""
    dice = (
        [1, 1, 1, 2, 6]  # Ones = 3
        + [2, 2, 2, 3, 1]  # Twos = 6
        + [3, 3, 3, 2, 5]  # Threes = 9
        + [4, 4, 4, 5, 3]  # Fours = 12
        + [5, 5, 5, 4, 2]  # Fives = 15
        + [6, 6, 6, 6, 4]  # Sixes = 24: four sixes, so the sum goes above 63
    )
    keys = []
    for category in ["Ones", "Twos", "Threes", "Fours", "Fives", "Sixes"]:
        keys += roll() + choose(category)  # one roll and one score per round
    keys.append("n")

    screen = play(dice, keys)

    assert screen.scores["Bonus"] == ""


def test_new_game_from_the_end_screen(play):
    """Tests that at the end of the game a player can start a new game"""
    dice = [1, 2, 3, 4, 5] * 15
    keys = play_whole_game()
    keys.append("n")
    screen = play(dice, keys)

    assert screen.final is None
    assert "Round 1 of 15" in screen.info


def test_end_screen_shows_bonus(play):
    """Test that the end screen shows bonus"""
    dice = (
        [1, 1, 1, 2, 6]  # Ones = 3
        + [2, 2, 2, 3, 1]  # Twos = 6
        + [3, 3, 3, 2, 5]  # Threes = 9
        + [4, 4, 4, 5, 3]  # Fours = 12
        + [5, 5, 5, 4, 2]  # Fives = 15
        + [6, 6, 6, 6, 4]  # Sixes = 24: four sixes, so the sum goes above 63
        + [1, 2, 3, 5, 5] * 9
    )
    keys = play_whole_game()
    screen = play(dice, keys)

    assert screen.details == "Upper section: 69   Bonus: yes, 50 points"


@pytest.mark.parametrize(
    "total, verdict",
    [
        (300, "Outstanding! A score for the wall."),
        (250, "Very good! The dice liked you."),
        (200, "Good game."),
        (150, "Not bad. The dice were against you."),
        (149, "Better luck next time."),
    ],
)
def test_output_message_for_total(play, monkeypatch, total, verdict):
    """Test the verdict/output message of various total ranges"""
    monkeypatch.setattr(Game, "totals", lambda self: (total, 0, False))
    dice = [1, 2, 3, 4, 5] * 15
    keys = play_whole_game()
    screen = play(dice, keys)
    assert screen.verdict == verdict
