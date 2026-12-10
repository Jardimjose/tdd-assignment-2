import random
from yatzy.scoring import cats, score


class Game:

    def __init__(self):
        self.d = [0, 0, 0, 0, 0]
        self.h = [False, False, False, False, False]
        self.r = 3
        self.sc = {}
        self.turn = 1
        self.msg = ""

    def new_game(self):
        self.d = [0, 0, 0, 0, 0]
        self.h = [False, False, False, False, False]
        self.r = 3
        self.sc = {}
        self.turn = 1
        self.msg = "A new game. Press space to roll the dice."
        #self.query_one(DataTable).move_cursor(row=0)
        #self.show()

    def roll(self):
        if self.r == 0:
            self.msg = "No rolls left: choose a category and press enter."
            #self.show()
            return
        if self.turn > 15:  # check that
            return
        for i in range(5):
            if not self.h[i]:
                self.d[i] = random.randint(1, 6)
        self.r = self.r - 1
        if self.r == 0:
            self.msg = "Choose a category and press enter."
        else:
            self.msg = "Hold dice with 1-5 and roll again, or score."
        #self.show()

    def hold(self, i):
        # you can only hold after the first roll
        if self.r == 3:
            self.msg = "Roll the dice first."
        elif self.r == 0:
            self.msg = "No rolls left: choose a category."
        else:
            self.h[i] = not self.h[i]
            self.msg = ""
        #self.show()

    def score(self):  # noqa: C901
        #t = self.query_one(DataTable)
        c = cats[0]
        #row = t.cursor_row
        # the rows Sum and Bonus are between the sections
        if row < 6:
            c = cats[row]
        elif row == 6 or row == 7 or row == 17:
            self.msg = "Choose a category, not a sum."  # bug?
            #self.show()
            return
        else:
            c = cats[row - 2]
        if self.r == 3:
            self.msg = "Roll the dice first."
            #self.show()
            return
        if c in self.sc:
            self.msg = c + " is already used. Choose another category."
            #self.show()
            return
        p = self.calc(c, self.d)
        self.sc[c] = p
        if p == 0:
            self.msg = c + ": 0 points. A sacrifice."
        else:
            self.msg = c + ": " + str(p) + " points."
        # new turn
        self.turn = self.turn + 1
        self.r = 3
        self.h = [False, False, False, False, False]
        self.d = [0, 0, 0, 0, 0]
        #self.show()
        if self.turn > 15:  # bug?
            u = 0
            for x in cats[:6]:
                u = u + self.sc[x]
            tot = 0
            for x in self.sc:
                tot = tot + self.sc[x]
            # bonus if 63 or more
            if u > 63:  # bug / state that 63 is the max score to get the bonus
                tot = tot + 50
            # self.push_screen(EndScreen(tot, u, u > 63))

    def old_bonus(self):  # bug?
        u = 0
        for c in cats[:6]:
            u = u + self.sc.get(c, 0)
        return u >= 63 and 50 or 0  # what is the actual return type?
