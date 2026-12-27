"""Unit tests of the dice and rolls in Game, without the user interface."""

import random

import pytest

from yatzy.game import Game


class FakeRng:
    def __init__(self, values):
        self.values = iter(values)

    def randint(self, a, b):
        return next(self.values)


def test_new_game_has_three_rolls_left():
    """A round starts with three rolls."""
    game = Game()
    rolls_left = 3
    assert game.r == rolls_left


def test_each_roll_uses_one_roll():
    """Each roll uses one of the three rolls: 3, 2, 1, 0."""
    game = Game()
    for expected in [2, 1, 0]:
        game.roll()
        assert game.r == expected


def test_fourth_roll_is_refused():
    """A fourth roll changes neither the dice nor the rolls left."""
    game = Game()
    for _ in range(3):
        game.roll()
    dice_before = list(game.d)

    game.roll()

    assert game.r == 0
    assert game.d == dice_before


def test_fourth_roll_sets_no_rolls_left_message():
    """A fourth roll tells the player that no rolls are left."""
    game = Game()
    for _ in range(3):
        game.roll()

    game.roll()
    assert "No rolls left" in game.msg


def test_message_after_first_roll_says_hold_or_roll_again():
    """After the first roll, the player may hold dice and roll again, or score."""
    game = Game()

    game.roll()

    assert "roll again, or score." in game.msg


def test_message_after_third_roll_says_choose_a_category():
    """After the last roll, the player is told to choose a category."""
    game = Game()

    for _ in range(3):
        game.roll()

    assert "Choose a category" in game.msg


def test_rolled_dice_are_between_one_and_six():
    """Every rolled die shows 1 to 6."""
    game = Game()
    game.roll()
    for die in game.d:
        assert 1 <= die <= 6


def test_hold_before_first_roll_is_refused():
    game = Game()
    holds_before = list(game.h)

    game.hold(0)

    assert game.h == holds_before


def test_hold_before_first_roll_sets_roll_first_message():
    game = Game()

    game.hold(0)

    assert game.msg == "Roll the dice first."


def test_hold_after_a_roll_holds_the_die():
    game = Game()
    game.r = 2

    game.hold(1)

    assert game.h[1] is True
    assert game.msg == ""


def test_hold_twice_releases_the_die():
    game = Game()
    game.r = 2

    game.hold(1)
    game.hold(1)

    assert game.h[1] is False
    assert game.msg == ""


def test_held_die_keeps_its_value_when_rolling(monkeypatch):
    monkeypatch.setattr(random, "randint", lambda a, b: 6)
    game = Game()
    game.r = 2
    game.d = [1, 2, 3, 4, 5]
    game.h = [False, True, False, False, False]

    game.roll()

    assert game.d[1] == 2
    assert game.d == [6, 2, 6, 6, 6]


def test_hold_after_last_roll_is_refused():
    game = Game()
    game.r = 0
    game.h = [False, True, False, False, False]
    holds_before = list(game.h)

    game.hold(0)

    assert game.h == holds_before
    assert game.msg == "No rolls left: choose a category."


def test_new_game_resets_dice_holds_and_rolls():
    game = Game()
    game.d = [1, 2, 3, 4, 5]
    game.h = [True, False, True, False, True]
    game.r = 0
    game.sc = {"ones": 3}
    game.turn = 5
    game.msg = "Choose a category and press enter."

    game.new_game()

    assert game.d == [0, 0, 0, 0, 0]
    assert game.h == [False, False, False, False, False]
    assert game.r == 3
    assert game.sc == {}
    assert game.turn == 1
    assert game.msg == "A new game. Press space to roll the dice."


def test_scoring_resets_dice_holds_and_rolls_for_next_round():
    game = Game()
    game.r = 1
    game.d = [1, 1, 1, 2, 3]
    game.h = [True, True, True, False, False]
    game.turn = 2

    scored = game.score_category("Ones")

    assert scored is True
    assert game.d == [0, 0, 0, 0, 0]
    assert game.h == [False, False, False, False, False]
    assert game.r == 3
    assert game.turn == 3


def test_roll_uses_the_given_random_generator():
    game = Game()
    rng = FakeRng([2, 4, 6, 1, 3])

    game.roll(rng)

    assert game.d == [2, 4, 6, 1, 3]
    assert game.r == 2


def test_only_unheld_dice_change_with_a_given_generator():
    game = Game()
    game.r = 2
    game.d = [1, 2, 3, 4, 5]
    game.h = [False, True, False, True, False]
    rng = FakeRng([6, 6, 6])

    game.roll(rng)

    assert game.d == [6, 2, 6, 4, 6]
    assert game.r == 1


def test_hold_with_negative_index_is_refused():
    game = Game()
    game.r = 2
    game.h = [False, False, False, False, False]
    holds_before = list(game.h)

    game.hold(-1)

    assert game.h == holds_before
    assert game.msg == "Choose a die from 1 to 5."


def test_hold_with_index_above_four_is_refused():
    game = Game()
    game.r = 2
    game.h = [False, False, False, False, False]
    holds_before = list(game.h)

    game.hold(5)

    assert game.h == holds_before
    assert game.msg == "Choose a die from 1 to 5."


@pytest.mark.xfail(strict=True, reason="bug: no message when rolling after the last round")
def test_roll_after_last_round_is_refused():
    game = Game()
    game.turn = 16
    game.r = 3
    game.d = [1, 2, 3, 4, 5]
    dice_before = list(game.d)

    game.roll()

    assert game.r == 3
    assert game.d == dice_before
    assert game.msg == "The game is over. Press n for a new game."
