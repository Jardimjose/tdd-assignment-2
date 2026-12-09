"""Characterisation tests: what the game does today, bugs and all, through its user interface."""

import pytest

from helper import (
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
    assert screen.scores["Bonus"] == ""  # Bug: bonus not awarded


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


def test_first_roll_shows_the_dice(play):
    """this funtion tests the behavior of the 1st round- rolling, show values, remianing rolls"""
    screen = play([6, 2, 3, 4, 1], roll())
    assert screen.dice == [6, 2, 3, 4, 1]
    assert "● ● ○" in screen.info  # `in`- tests for a substring in a larger string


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


def test_pressing_a_die_twice_releases_it(play):
    """A held die is released when the player presses its key again."""
    screen = play([1, 2, 3, 4, 6], roll() + hold(1))
    assert screen.held == [True, False, False, False, False]  # pressing 1 hold the die

    screen_after_one_pass = play([1, 2, 3, 4, 6], roll() + hold(1) + hold(1))  # releases die"
    assert screen_after_one_pass.held == [False, False, False, False, False]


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


def test_hold_after_the_last_roll_is_refused(play):
    """Die holding disabled after all the three rolls & only a message is shown."""
    dice = [1, 2, 3, 4, 5] + [6, 5, 4, 3, 2] + [2, 2, 3, 3, 4]  # 5 dice each per roll
    keys = rolls_three_times() + hold(1)  # Try holding a die after the three rolls are used.

    screen = play(dice, keys)
    assert screen.status == "No rolls left: choose a category."  # the refusal message is shown
    assert screen.held == [False, False, False, False, False]  # dice is not held


def test_zero_points_is_a_sacrifice(play):
    dice = [1, 2, 3, 4, 5]
    keys = roll() + choose("Sixes")
    screen = play(dice, keys)

    assert screen.scores["Sixes"] == "0"
    assert screen.scores["Total"] == "0"
    assert screen.status == "Sixes: 0 points. A sacrifice."


def test_whole_game_shows_the_end_screen(play):
    """After the last category is scored, the end screen shows the total, bonus and a verdict."""
    dice = [1, 2, 3, 4, 5] * 15  # the same roll in all 15 rounds: no pairs, so no known bugs
    keys = play_whole_game()

    screen = play(dice, keys)

    print(screen)
    # Upper section 1+2+3+4+5+0 = 15, Small straight 15, Chance 15, the rest 0: 45 in all.
    assert screen.final == "45"
    assert screen.scores["Total"] == "45"
    assert screen.details == screen.details == "Upper section: 15   Bonus: no"
    assert screen.verdict == "Better luck next time."
