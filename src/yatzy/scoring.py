# the categories
cats = [
    "Ones",
    "Twos",
    "Threes",
    "Fours",
    "Fives",
    "Sixes",
    "One pair",
    "Two pairs",
    "Three of a kind",
    "Four of a kind",
    "Small straight",
    "Large straight",
    "Full house",
    "Chance",
    "Yatzy",
]

bonus_limit = 63
bonus = 50


def score(category, dice):  # noqa: C901
    # count the dice
    n = [0, 0, 0, 0, 0, 0, 0]
    for x in dice:
        n[x] = n[x] + 1
    if category == "Ones":
        return n[1] * 1
    elif category == "Twos":
        return n[2] * 2
    elif category == "Threes":
        return n[3] * 3
    elif category == "Fours":
        return n[4] * 4
    elif category == "Fives":
        return n[5] * 5
    elif category == "Sixes":
        return n[6] * 6
    elif category == "One pair":
        highest_value = 0
        for v in range(1, 7):
            if n[v] >= 2 and v > highest_value:
                highest_value = v

        return highest_value * 2

    elif category == "Two pairs":
        p = []
        for v in range(1, 7):
            if n[v] >= 2:
                p.append(v)
        if len(p) == 2:  # only 2 different faces
            return p[-1] * 2 + p[-2] * 2
        return 0
    elif category == "Three of a kind":
        for v in range(6, 0, -1):
            if n[v] >= 3:
                return v * 3
        return 0
    elif category == "Four of a kind":
        for v in range(6, 0, -1):
            if n[v] >= 4:
                return v * 4
        return 0
    elif category == "Small straight":
        if n[1] == 1 and n[2] == 1 and n[3] == 1 and n[4] == 1 and n[5] == 1:
            return 15
        return 0
    elif category == "Large straight":
        if n[2] == 1 and n[3] == 1 and n[4] == 1 and n[5] == 1 and n[6] == 1:
            return 20
        return 0
    elif category == "Full house":
        if 3 in n and 2 in n:
            return sum(dice)
        return 0
    elif category == "Chance":
        return sum(dice)
    elif category == "Yatzy":
        if 5 in n:  # is this bug?
            return 50
        return 0


def upper_section_bonus(total):
    if total >= bonus_limit:
        return bonus
    return 0
