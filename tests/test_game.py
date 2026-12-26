import pytest

from yatzy.game import Game


@pytest.mark.xfail(strict=True, reason="totals() crashes when a category is not scored yet")
def test_totals_at_start_of_game():
    """this function will test that the start of the game the totals are 0"""
    game = Game()
    totals = game.totals()
    assert totals == (0, 0, False)
