"""Unit tests of the dice and rolls in Game, without the user interface."""

from yatzy.game import Game


def test_new_game_has_three_rolls_left():
    """A round starts with three rolls."""
    game = Game()
    rolls_left = 3
    assert game.r == rolls_left
