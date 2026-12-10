"""Characterisation tests: what the game does today, bugs and all, through its user interface."""

import pytest

from helper import (
    CATEGORIES,
    choose,
    empty_scorecard,
    hold,
    play_whole_game,
    roll,
    roll_hold_reroll_and_score,
    rolls_three_times,
)


def test_start_screen(play):
    expected_status = "Press space to roll the dice."

    screen = play([], [])
    assert "Round 1 of 15" in screen.info
    assert expected_status == screen.status
    assert screen.scores == empty_scorecard()  # test all ROWS at the start of the game.
    assert screen.dice == [0, 0, 0, 0, 0]  # Tests if all dice is not rolled at atart
    assert screen.held == [False, False, False, False, False]  # Tests if no dice is held at start.
    # Nothing is rolled yet, so no category has a possible score; Sum shows the way to the bonus.
    assert all(screen.possible[category] == "" for category in CATEGORIES)
    assert screen.possible["Sum"] == "0/63"


def test_first_roll_shows_the_dice(play):
    """this funtion tests the behavior of the 1st round- rolling, show values, remianing rolls"""
    screen = play([6, 2, 3, 4, 1], roll())
    assert screen.dice == [6, 2, 3, 4, 1]
    assert "● ● ○" in screen.info  # `in`- tests for a substring in a larger string


def test_possible_column_after_a_roll(play):
    screen = play([1, 1, 4, 4, 4], roll())

    expected_one_pair = "2"  # Known Bug: normal behaviour should be 8
    expected_two_pairs = "10"
    expected_three_of_a_kind = "12"
    expected_full_house = "14"
    expected_chance = "14"

    assert "Round 1 of 15" in screen.info
    assert screen.possible["One pair"] == expected_one_pair
    assert screen.possible["Two pairs"] == expected_two_pairs
    assert screen.possible["Three of a kind"] == expected_three_of_a_kind
    assert screen.possible["Full house"] == expected_full_house
    assert screen.possible["Chance"] == expected_chance
    assert screen.scores == empty_scorecard()


def test_third_roll_message(play):
    dice = [3, 1, 6, 2, 2] + [5, 4, 1, 6, 3] + [2, 6, 4, 4, 1]
    keys = rolls_three_times()
    expected_status = "Choose a category and press enter."
    expected_info = "Round 1 of 15     Rolls ○ ○ ○ "
    expected_dice = [2, 6, 4, 4, 1]
    expected_twos = "2"
    screen = play(dice, keys)

    assert screen.status == expected_status  # the message changes after the last roll
    assert screen.info == expected_info  # still round 1, and all three rolls are used
    assert screen.dice == expected_dice  # the screen shows the third roll, not an earlier one
    assert screen.possible["Twos"] == expected_twos  # Possible follows the last roll
    assert screen.scores == empty_scorecard()  # nothing is scored until a category is chosen


def test_hold_before_rolling_is_refused(play):
    """Holding a die before the first roll is refused with a message to user."""
    screen = play([], hold(1))  ##player tries to hold before roll
    assert screen.status == "Roll the dice first."
    assert screen.held == [
        False,
        False,
        False,
        False,
        False,
    ]  ##the bool[] to confirm no die is held


def test_pressing_a_die_twice_releases_it(play):
    """A held die is released when the player presses its key again."""
    screen = play([1, 2, 3, 4, 6], roll() + hold(1))
    assert screen.held == [True, False, False, False, False]  # pressing 1 hold the die

    screen_after_one_pass = play([1, 2, 3, 4, 6], roll() + hold(1) + hold(1))  # releases die"
    assert screen_after_one_pass.held == [False, False, False, False, False]


def test_held_dice_keep_their_value(play):
    screen = play([1, 2, 2, 4, 3, 2, 5, 6], roll() + hold(2, 3) + roll())

    assert screen.held == [False, True, True, False, False]
    assert screen.dice == [2, 2, 2, 5, 6]


def test_hold_after_the_last_roll_is_refused(play):
    """Die holding disabled after all the three rolls & only a message is shown."""
    dice = [1, 2, 3, 4, 5] + [6, 5, 4, 3, 2] + [2, 2, 3, 3, 4]  # 5 dice each per roll
    keys = rolls_three_times() + hold(1)  # Try holding a die after the three rolls are used.

    screen = play(dice, keys)
    assert screen.status == "No rolls left: choose a category."  # the refusal message is shown
    assert screen.held == [False, False, False, False, False]  # dice is not held


def test_fourth_roll_is_refused(play):
    """A fourth roll is refused with a message, and the dice from the third roll stay."""
    dice = [1, 2, 3, 4, 5] + [6, 5, 4, 3, 2] + [2, 2, 3, 3, 4]  # 3 rolls = exactly 15 values
    keys = rolls_three_times() + roll()  # Try a fourth roll after the three roles.

    screen = play(dice, keys)
    assert screen.status == "No rolls left: choose a category and press enter."  # refused
    assert screen.dice == [2, 2, 3, 3, 4]  # The dice from the third roll is unchanged


def test_holds_and_dice_reset_after_scoring(play):
    dice = [1, 3, 5, 6, 2] + [4, 1, 6]
    dice_to_hold = [2, 5]
    keys = roll_hold_reroll_and_score(dice_to_hold, "Chance")
    screen = play(dice, keys)

    assert screen.held == [False, False, False, False, False]
    assert screen.dice == [0, 0, 0, 0, 0]
    assert "Round 2 of 15" in screen.info
    assert "Rolls ● ● ●" in screen.info
    assert screen.scores["Chance"] == "16"


def test_a_roll_scored_as_chance(play):
    screen = play([1, 2, 3, 4, 5], roll() + choose("Chance"))

    assert screen.scores["Chance"] == "15"
    assert screen.scores["Total"] == "15"
    assert screen.status == "Chance: 15 points."
    assert "Round 2 of 15" in screen.info


@pytest.mark.parametrize(
    "dice,category,points",
    [
        ([1, 1, 2, 4, 6], "Ones", 2),
        ([2, 4, 2, 4, 6], "Ones", 0),
        ([2, 2, 2, 2, 3], "Twos", 8),
        ([4, 3, 3, 1, 3], "Twos", 0),
        ([4, 3, 3, 1, 3], "Threes", 9),
        ([2, 5, 5, 5, 4], "Threes", 0),
        ([4, 4, 4, 4, 6], "Fours", 16),
        ([2, 2, 2, 2, 3], "Fours", 0),
        ([2, 5, 5, 5, 3], "Fives", 15),
        ([2, 4, 6, 6, 1], "Fives", 0),
        ([2, 3, 6, 6, 1], "Sixes", 12),
        ([4, 3, 3, 1, 3], "Sixes", 0),
        ([4, 3, 3, 1, 3], "One pair", 6),
        ([5, 4, 3, 2, 1], "One pair", 0),
        pytest.param(
            [
                2,
                2,
                5,
                5,
                1,
            ],
            "One pair",
            10,
            marks=pytest.mark.xfail(strict=True, reason="returns 4, correct is 10"),
        ),
        ([2, 2, 5, 5, 1], "Two pairs", 14),
        ([1, 1, 2, 4, 6], "Two pairs", 0),
        ([2, 2, 5, 5, 5], "Two pairs", 14),
        pytest.param(
            [
                5,
                5,
                5,
                5,
                1,
            ],
            "Two pairs",
            0,
            marks=pytest.mark.xfail(
                strict=True, reason="four of a kind counts as two pairs: 20, not 0"
            ),
        ),
        ([2, 5, 5, 5, 3], "Three of a kind", 15),
        ([2, 3, 6, 6, 1], "Three of a kind", 0),
        ([4, 4, 4, 4, 5], "Three of a kind", 12),
        ([4, 4, 4, 4, 5], "Four of a kind", 16),
        ([2, 3, 6, 6, 1], "Four of a kind", 0),
        ([3, 3, 3, 3, 3], "Four of a kind", 12),
        ([5, 4, 3, 2, 1], "Small straight", 15),
        ([2, 3, 4, 5, 6], "Small straight", 0),
        ([1, 2, 3, 4, 4], "Small straight", 0),
        ([2, 3, 4, 5, 6], "Large straight", 20),
        ([5, 4, 3, 2, 1], "Large straight", 0),
        ([5, 5, 5, 5, 5], "Yatzy", 50),
        ([4, 4, 4, 4, 5], "Yatzy", 0),
        ([1, 1, 1, 1, 1], "Yatzy", 50),
        ([6, 1, 6, 1, 1], "Full house", 15),
        ([2, 3, 4, 5, 6], "Full house", 0),
        pytest.param(
            [5, 5, 5, 5, 5],
            "Full house",
            0,
            marks=pytest.mark.xfail(strict=True, reason="returns 25, expected 0"),
        ),
        ([4, 3, 3, 1, 3], "Chance", 14),
    ],
)
def test_score_of_each_category(play, dice, category, points):
    """Each category scores the dice as the game does today; known bugs are xfail."""
    screen = play(dice, roll() + choose(category))
    assert screen.scores[category] == str(points)


def test_scoring_bf_first_roll_is_refused(play):
    """This fuction tests if its possible to score before the first roll"""
    screen = play([], choose("Four of a kind"))

    assert screen.status == "Roll the dice first."
    assert (
        screen.scores == empty_scorecard()
    )  # test all ROWS at the start of the game, even 'four of a kind', needed in this test


def test_scoring_bf_roll_in_next_round_is_refused(play):
    """This fuction tests if its possible to score before rolling the next round"""
    screen = play([1, 2, 4, 4, 6], roll() + choose("Fours") + choose("Fives"))

    assert "Round 2 of 15" in screen.info
    assert screen.status == "Roll the dice first."
    assert screen.scores["Fours"] == "8"
    assert screen.scores["Fives"] == ""
    assert screen.scores["Sum"] == "8"
    assert screen.scores["Total"] == "8"


@pytest.mark.parametrize("category", ["Sum", "Bonus", "Total"])
def test_choosing_a_sum_row_is_refused(play, category):
    """Choosing Sum, Bonus or Total is refused with a message, and the round goes on."""
    screen = play([1, 1, 1, 1, 5], roll() + choose(category))
    assert screen.status == "Choose a category, not a sum."
    assert "Round 1 of 15" in screen.info


def test_category_used_twice_is_refused(play):
    """Scoring a category that is already used is refused & the first score is saved."""
    dice = [1, 2, 3, 4, 5] + [6, 6, 6, 6, 6]  # round 1: Chance = 15, round 2: five sixes
    keys = roll() + choose("Chance") + roll() + choose("Chance")  # Chance twice

    screen = play(dice, keys)
    assert screen.status == "Chance is already used. Choose another category."  # refused
    assert screen.scores["Chance"] == "15"  # the first score is kept and not replaced by the second
    assert "Round 2 of 15" in screen.info  # a refused move should not start a new round


def test_zero_points_is_a_sacrifice(play):
    dice = [1, 2, 3, 4, 5]
    keys = roll() + choose("Sixes")
    screen = play(dice, keys)

    assert screen.scores["Sixes"] == "0"
    assert screen.scores["Total"] == "0"
    assert screen.status == "Sixes: 0 points. A sacrifice."
    assert "Round 2 of 15" in screen.info  # a sacrifice still ends the round


def test_sum_row_after_two_upper_categories(play):
    """The Sum row adds up the upper section and shows how far it is to 63 for the bonus."""
    dice = [2, 2, 1, 3, 4] + [5, 5, 5, 1, 2]  # round 1: Twos = 4, round 2: Fives = 15
    keys = roll() + choose("Twos") + roll() + choose("Fives")

    screen = play(dice, keys)
    assert screen.scores["Sum"] == "19"  # 4 + 15
    assert screen.possible["Sum"] == "19/63"  # the way to the bonus, in the Possible column
    assert screen.scores["Bonus"] == ""  # 19 is far from 63, so no bonus yet
    assert screen.scores["Total"] == "19"  # nothing scored in the lower section yet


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
    assert screen.scores["Bonus"] == ""  # Bug: bonus not awarded


@pytest.mark.xfail(strict=True, reason="bug: the game checks u > 63, the rule is 63 or more")
def test_bonus_is_given_at_exactly_63(play):
    """The README says 63 or more gives the bonus of 50, so exactly 63 must give it."""
    dice = (
        [1, 1, 1, 2, 6]  # Ones = 3
        + [2, 2, 2, 3, 1]  # Twos = 6
        + [3, 3, 3, 2, 5]  # Threes = 9
        + [4, 4, 4, 5, 3]  # Fours = 12
        + [5, 5, 5, 4, 2]  # Fives = 15
        + [6, 6, 6, 3, 4]  # Sixes = 18. Resulting to sum of exactly 63
    )
    keys = []
    for category in ["Ones", "Twos", "Threes", "Fours", "Fives", "Sixes"]:
        keys += roll() + choose(category)  # one roll and one score per round

    screen = play(dice, keys)
    assert screen.scores["Sum"] == "63"
    assert screen.scores["Bonus"] == "50"  # 63 or more gives the bonus
    assert screen.scores["Total"] == "113"


def test_whole_game_shows_the_end_screen(play):
    """After the last category is scored, the end screen shows the total, bonus and a verdict."""
    dice = [1, 2, 3, 4, 5] * 15  # the same roll in all 15 rounds: no pairs, so no known bugs
    keys = play_whole_game()

    screen = play(dice, keys)

    # Upper section 1+2+3+4+5+0 = 15, Small straight 15, Chance 15, the rest 0: 45 in all.
    assert screen.final == "45"
    assert screen.scores["Total"] == "45"
    assert screen.details == screen.details == "Upper section: 15   Bonus: no"
    assert screen.verdict == "Better luck next time."


def test_new_game_resets_everything(play):
    screen = play(
        [3, 2, 3, 4, 1, 4, 4, 3, 4, 1],
        roll()
        + choose("Threes")  # register a score
        + roll()
        + hold(1, 2, 4)
        + ["n"],
    )  # holds some dice and restart the game

    expected_status = "A new game. Press space to roll the dice."
    expected_dice = [0, 0, 0, 0, 0]  # expect dice area to be empty

    assert "Round 1 of 15" in screen.info
    assert "Rolls ● ● ●" in screen.info
    assert expected_status == screen.status
    assert screen.scores == empty_scorecard()
    assert screen.held == [False, False, False, False, False]
    assert screen.dice == expected_dice
