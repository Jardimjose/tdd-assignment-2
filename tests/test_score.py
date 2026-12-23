# Test for ones

import pytest

from yatzy.scoring import score


@pytest.mark.parametrize(
    "face, category",
    [
        (1, "Ones"),
        (2, "Twos"),
        (3, "Threes"),
        (4, "Fours"),
        (5, "Fives"),
        (6, "Sixes"),
    ],
)
@pytest.mark.parametrize("count", [0, 1, 2, 3, 4, 5])
def test_upper_categories_sum_only_dice_with_matching_value(face, category, count):
    remaining_face = 5 if face == 6 else 6
    dice = [face] * count + [remaining_face] * (5 - count)

    expected = face * count

    assert score(category, dice) == expected


@pytest.mark.parametrize(
    "dice, expected",
    [
        ([2, 2, 5, 6, 3], 4),
        pytest.param(
            [2, 2, 3, 6, 6],
            12,
            marks=pytest.mark.xfail(
                strict=True,
                reason="bug: One pair sums lowerest pair, not the highest",
            ),
        ),
        ([5, 2, 1, 5, 5], 10),
        ([1, 2, 5, 6, 3], 0),
        ([2, 2, 2, 2, 6], 4),
        ([6, 6, 6, 6, 6], 12),
    ],
)
def test_one_pair_sums_the_highest_pair(dice, expected):
    # rule: the sum of the two dice of the highest pair.
    assert score("One pair", dice) == expected
