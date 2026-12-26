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
        ([2, 2, 3, 6, 6], 12),
        ([5, 2, 1, 5, 5], 10),
        ([1, 2, 5, 6, 3], 0),
        ([2, 2, 2, 2, 6], 4),
        ([6, 6, 6, 6, 6], 12),
    ],
)
def test_one_pair_sums_the_highest_pair(dice, expected):
    # rule: the sum of the two dice of the highest pair.
    assert score("One pair", dice) == expected


@pytest.mark.parametrize(
    "dice, expected",
    [
        ([2, 2, 2, 3, 3], 10),
        ([2, 2, 6, 6, 1], 16),
        ([1, 2, 1, 5, 5], 12),
        ([1, 2, 3, 4, 5], 0),
        ([1, 2, 5, 3, 3], 0),
        pytest.param(
            [2, 2, 2, 2, 2],
            0,
            marks=pytest.mark.xfail(
                strict=True,
                reason="bug: two pairs of same face should not be added up",
            ),
        ),
        pytest.param(
            [2, 2, 1, 2, 2],
            0,
            marks=pytest.mark.xfail(
                strict=True,
                reason="bug: two pairs of same face should not be added up",
            ),
        ),
    ],
)
def test_two_pairs_sum_two_pairs_of_different_faces(dice, expected):
    assert score("Two pairs", dice) == expected
