# Test for ones

import pytest

from yatzy.scoring import score


@pytest.mark.parametrize(
    "dice, expected",
    [
        ([5, 3, 2, 6, 6], 0),
        ([2, 4, 1, 4, 6], 1),
        ([2, 1, 2, 2, 1], 2),
        ([1, 1, 1, 4, 6], 3),
        ([1, 1, 1, 2, 1], 4),
        ([1, 1, 1, 1, 1], 5),
    ],
)
def test_ones_sums_only_dice_with_value_one(dice, expected):
    assert score("Ones", dice) == expected
