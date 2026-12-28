"""Unit tests of the rules in Game (scoring, rounds, sums and bonus), without the user interface."""

import pytest

from yatzy.game import Game
from yatzy.scoring import cats

# Test list:
# Scoring a category:
#   [x] Scoring before the first roll is refused
#   [x] Scoring before the first roll shows "Roll the dice first."
#   [x] Scoring after a roll is accepted (returns True)
#   [x] A category can be scored only once
#   [x] Scoring a used category shows that it is already used
#   [x] Scoring a category moves the turn on by one
#   [x] Scoring 0 points is a sacrifice
# Possible score:
#   [x] No possible score before the first roll
#   [x] The possible score after a roll is what the category gives
# Rounds:
#   [x] The game ends after 15 rounds
# Sums and bonus:
#   [x] A game can start from a given scorecard
#   [x] The upper sum adds the six upper categories
#   [ ] An upper sum of exactly 63 gives the bonus (bug)
#   [X] An upper sum of 62 gives no bonus


# Scoring a category


def test_scoring_before_the_first_roll_is_refused():
    """Before the first roll, a category cannot be scored."""
    game = Game()

    accepted = game.score_category("Chance")

    assert accepted is False
    assert "Chance" not in game.sc


def test_scoring_before_the_first_roll_shows_roll_the_dice_first():
    """Before the first roll, the player is told to roll the dice first."""
    game = Game()

    game.score_category("Chance")

    assert game.msg == "Roll the dice first."


def test_scoring_after_a_roll_is_accepted():
    """After a roll, a category can be scored, and the game says yes."""
    game = Game()
    game.roll()
    accepted = game.score_category("Chance")
    assert accepted is True
    assert "Chance" in game.sc


def test_a_category_can_be_scored_only_once():
    """A category that is already used is refused, and its first score stays."""
    game = Game()
    game.roll()
    game.score_category("Chance")
    first_score = game.sc["Chance"]
    game.roll()

    accepted = game.score_category("Chance")

    assert accepted is False
    assert game.sc["Chance"] == first_score


def test_scoring_a_used_category_shows_that_it_is_already_used():
    """A used category tells the player to choose another one."""
    game = Game()
    game.roll()
    game.score_category("Chance")
    game.roll()

    game.score_category("Chance")

    assert game.msg == "Chance is already used. Choose another category."


def test_scoring_a_category_moves_the_turn_on_by_one():
    """Scoring a category ends the round, and the next round begins."""
    game = Game()
    game.roll()

    game.score_category("Chance")

    assert game.turn == 2


def test_scoring_zero_points_is_a_sacrifice():
    """A category that gives 0 points is scored as a sacrifice."""
    game = Game()
    game.roll()
    game.d = [1, 2, 3, 4, 6]

    game.score_category("Yatzy")

    assert game.sc["Yatzy"] == 0
    assert game.msg == "Yatzy: 0 points. A sacrifice."


# Possible score


def test_no_possible_score_before_the_first_roll():
    """Before the first roll, no category has a possible score."""
    game = Game()

    possible = game.possible_score("Chance")

    assert possible is None


def test_possible_score_after_a_roll_is_what_the_category_gives():
    """After a roll, the possible score is the points the category would give."""
    game = Game()
    game.roll()
    game.d = [1, 2, 3, 4, 6]

    possible = game.possible_score("Chance")

    assert possible == 16


# Rounds


def test_the_game_ends_after_15_rounds():
    """After 15 rounds, every category is used and no more rolls are allowed."""
    game = Game()
    for category in cats:
        game.roll()
        game.score_category(category)

    game.roll()

    assert game.turn == 16
    assert game.r == 3


# Sums and bonus


def test_a_game_can_start_from_a_given_scorecard():
    """A test can start a game from a scorecard, without playing the rounds."""
    scorecard = {"Ones": 3, "Twos": 6}

    game = Game(scorecard)

    assert game.sc == scorecard


def test_the_upper_sum_adds_the_six_upper_categories():
    """The upper sum adds Ones to Sixes, and nothing from the lower section."""
    scorecard = {
        "Ones": 1,
        "Twos": 2,
        "Threes": 3,
        "Fours": 4,
        "Fives": 5,
        "Sixes": 6,
        "Chance": 20,
    }
    game = Game(scorecard)

    _, upper, _ = game.totals()

    assert upper == 21


@pytest.mark.xfail(strict=True, reason="bug: an upper sum of exactly 63 gives no bonus")
def test_an_upper_sum_of_exactly_63_gives_the_bonus():
    """An upper sum of exactly 63 gives the bonus of 50."""
    scorecard = {
        "Ones": 3,
        "Twos": 6,
        "Threes": 9,
        "Fours": 12,
        "Fives": 15,
        "Sixes": 18,
    }
    game = Game(scorecard)

    total, upper, bonus = game.totals()

    assert bonus is True
    assert total == 113


def test_an_upper_sum_of_62_gives_no_bonus():
    """An upper sum just below 63 gives no bonus."""
    scorecard = {
        "Ones": 2,
        "Twos": 6,
        "Threes": 9,
        "Fours": 12,
        "Fives": 15,
        "Sixes": 18,
    }
    game = Game(scorecard)

    total, upper, bonus = game.totals()

    assert bonus is False
    assert total == 62
