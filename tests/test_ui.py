from helper import play_whole_game


def test_end_of_game(play):
    dice = [1, 2, 3, 4, 5] * 15
    keys = play_whole_game()
    screen = play(dice, keys)

    assert screen.info == "Game over"
