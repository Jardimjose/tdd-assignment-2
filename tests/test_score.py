# Test for ones

import pytest

from yatzy.scoring import score, upper_section_bonus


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
        ([2, 2, 2, 2, 2], 0),
        ([2, 2, 1, 2, 2], 0),
    ],
)
def test_two_pairs_sum_two_pairs_of_different_faces(dice, expected):
    assert score("Two pairs", dice) == expected


@pytest.mark.parametrize(
    "category, dice, expected",
    [
        ("Three of a kind", [2, 2, 2, 3, 3], 6),
        ("Three of a kind", [2, 2, 6, 6, 1], 0),
        ("Three of a kind", [1, 2, 3, 4, 5], 0),
        ("Three of a kind", [5, 5, 5, 5, 5], 15),
        ("Three of a kind", [4, 5, 4, 4, 4], 12),
        ("Four of a kind", [2, 3, 3, 3, 3], 12),
        ("Four of a kind", [2, 2, 6, 6, 1], 0),
        ("Four of a kind", [2, 2, 6, 6, 6], 0),
        ("Four of a kind", [5, 5, 5, 5, 5], 20),
        ("Four of a kind", [1, 2, 3, 4, 5], 0),
    ],
)
def test_three_and_four_of_a_kind_sum_dice_of_same_face(category, dice, expected):
    assert score(category, dice) == expected


@pytest.mark.parametrize(
    "category, dice, expected",
    [
        ("Small straight", [1, 2, 3, 4, 5], 15),
        ("Small straight", [3, 5, 1, 4, 2], 15),
        ("Small straight", [1, 1, 1, 1, 1], 0),
        ("Small straight", [2, 3, 4, 5, 6], 0),
        ("Small straight", [1, 2, 6, 4, 5], 0),
        ("Small straight", [4, 4, 3, 2, 1], 0),
        ("Large straight", [1, 2, 3, 4, 5], 0),
        ("Large straight", [2, 3, 4, 5, 6], 20),
        ("Large straight", [6, 3, 5, 2, 4], 20),
        ("Large straight", [1, 2, 3, 4, 4], 0),
        ("Large straight", [2, 3, 4, 5, 5], 0),
        ("Large straight", [6, 6, 6, 6, 6], 0),
    ],
)
def test_small_and_large_straights_score_15_and_20(category, dice, expected):
    assert score(category, dice) == expected


@pytest.mark.parametrize(
    "dice, expected",
    [
        ([2, 2, 2, 3, 3], 12),
        ([5, 2, 5, 2, 5], 19),
        ([5, 3, 2, 2, 5], 0),
        ([1, 2, 3, 3, 3], 0),
        ([1, 1, 1, 1, 3], 0),
        ([4, 2, 3, 5, 6], 0),
        ([4, 4, 4, 4, 4], 0),
    ],
)
def test_full_house_sums_a_pair_and_three_of_a_kind(dice, expected):
    assert score("Full house", dice) == expected


@pytest.mark.parametrize(
    "dice, expected",
    [
        ([1, 2, 3, 4, 5], 15),  # small straight
        ([2, 3, 4, 5, 6], 20),  # large straight
        ([5, 2, 5, 2, 5], 19),
        ([4, 3, 2, 1, 5], 15),
        ([5, 4, 3, 3, 3], 18),  # threes
        ([1, 2, 1, 2, 1], 7),  # full house
        ([4, 3, 2, 1, 6], 16),
        ([6, 6, 6, 6, 6], 30),  # yatzy
        ([1, 1, 1, 1, 1], 5),
    ],
)
def test_chance_sums_all_five_dice(dice, expected):
    assert score("Chance", dice) == expected


@pytest.mark.parametrize(
    "dice, expected",
    [
        ([1, 2, 3, 4, 5], 0),
        ([2, 3, 4, 5, 6], 0),
        ([5, 2, 5, 2, 5], 0),
        ([5, 2, 5, 5, 5], 0),
        ([1, 1, 1, 1, 1], 50),
        ([2, 2, 2, 2, 2], 50),
        ([3, 3, 3, 3, 3], 50),
        ([4, 4, 4, 4, 4], 50),
        ([5, 5, 5, 5, 5], 50),
        ([6, 6, 6, 6, 6], 50),
    ],
)
def test_yatzy_scores_50_when_five_of_a_kind(dice, expected):
    assert score("Yatzy", dice) == expected


@pytest.mark.parametrize(
    "total, expected",
    [
        (0, 0),
        (52, 0),
        (62, 0),
        (63, 50),
        (64, 50),
        (75, 50),
    ],
)
def test_upper_section_give_bonus_when_accumulated_points_reach_63(total, expected):
    assert upper_section_bonus(total) == expected
