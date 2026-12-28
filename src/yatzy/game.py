import random

from yatzy.scoring import cats, score


# duplicates, d, h, r
class Game:
    def __init__(self, scorecard=None):
        self.start_round()
        self.sc = dict(scorecard or {})
        self.turn = 1
        self.msg = ""

    def new_game(self):
        self.start_round()
        self.sc = {}
        self.turn = 1
        self.msg = "A new game. Press space to roll the dice."

    def start_round(
        self,
    ):
        self.d = [0, 0, 0, 0, 0]
        self.h = [False, False, False, False, False]
        self.r = 3

    def roll(self, rng=random):
        if self.turn > 15:
            self.msg = "The game is over. Press n for a new game."
            return
        if self.r == 0:
            self.msg = "No rolls left: choose a category and press enter."
            return
        for i in range(5):
            if not self.h[i]:
                self.d[i] = rng.randint(1, 6)
        self.r = self.r - 1
        if self.r == 0:
            self.msg = "Choose a category and press enter."
        else:
            self.msg = "Hold dice with 1-5 and roll again, or score."

    def hold(self, i):
        # you can only hold after the first roll
        if self.r == 3:
            self.msg = "Roll the dice first."
        elif self.r == 0:
            self.msg = "No rolls left: choose a category."
        elif i < 0 or i >= len(self.h):
            self.msg = "Choose a die from 1 to 5."
        else:
            self.h[i] = not self.h[i]
            self.msg = ""

    def possible_score(self, c):
        if self.r < 3:
            return score(c, self.d)
        return None

    def score_category(self, c):  # noqa: C901
        # the rows Sum and Bonus are between the sections
        if self.r == 3:
            self.msg = "Roll the dice first."
            return False
        if c in self.sc:
            self.msg = c + " is already used. Choose another category."
            return False
        p = score(c, self.d)
        self.sc[c] = p
        if p == 0:
            self.msg = c + ": 0 points. A sacrifice."
        else:
            self.msg = c + ": " + str(p) + " points."
        # new turn
        self.turn = self.turn + 1
        self.start_round()
        return True

    def totals(self):
        u = 0
        for x in cats[:6]:
            u = u + self.sc.get(x, 0)
        tot = 0
        for x in self.sc:
            tot = tot + self.sc[x]
        # bonus if 63 or more
        if u > 63:  # bug / state that 63 is the max score to get the bonus
            tot = tot + 50
        return tot, u, u > 63

    def old_bonus(self):  # bug?
        u = 0
        for c in cats[:6]:
            u = u + self.sc.get(c, 0)
        return u >= 63 and 50 or 0  # what is the actual return type?
