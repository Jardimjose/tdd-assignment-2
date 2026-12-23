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
