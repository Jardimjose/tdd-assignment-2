from helper import CATEGORIES, choose, play_whole_game, roll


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
