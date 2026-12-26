from yatzy.game import Game


def test_totals_at_start_of_game():
    """this function will test that the start of the game the totals are 0"""
    game = Game()
    totals = game.totals()
    assert totals == (0, 0, False)
