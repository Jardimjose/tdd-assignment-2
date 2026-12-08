"""Yatzy in the terminal."""

import random

from rich.text import Text
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, Vertical
from textual.screen import ModalScreen
from textual.widgets import DataTable, Footer, Header, Static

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

# pips for each side of the die, row by row
faces = {
    0: ["         ", "    ?    ", "         "],
    1: ["         ", "    ●    ", "         "],
    2: [" ●       ", "         ", "       ● "],
    3: [" ●       ", "    ●    ", "       ● "],
    4: [" ●     ● ", "         ", " ●     ● "],
    5: [" ●     ● ", "    ●    ", " ●     ● "],
    6: [" ●     ● ", " ●     ● ", " ●     ● "],
}


class EndScreen(ModalScreen):
    """The screen at the end of the game."""

    BINDINGS = [
        Binding("n", "new", "New game"),
        Binding("q", "quit", "Quit"),
    ]

    def __init__(self, total, upper, bonus):
        super().__init__(id="end")
        self.total = total
        self.upper = upper
        self.bonus = bonus

    def compose(self) -> ComposeResult:
        if self.total >= 300:
            v = "Outstanding! A score for the wall."
        elif self.total >= 250:
            v = "Very good! The dice liked you."
        elif self.total >= 200:
            v = "Good game."
        elif self.total >= 150:
            v = "Not bad. The dice were against you."
        else:
            v = "Better luck next time."
        b = "Bonus: yes, 50 points" if self.bonus else "Bonus: no"
        with Vertical(id="dialog"):
            yield Static("GAME OVER", id="title")
            yield Static(str(self.total), id="final")
            yield Static("Upper section: " + str(self.upper) + "   " + b, id="details")
            yield Static(v, id="verdict")
            yield Static("[b]n[/b] new game    [b]q[/b] quit", id="keys")

    def action_new(self):
        self.app.pop_screen()
        self.app.new_game()


class YatzyApp(App):
    """The game."""

    TITLE = "Yatzy"
    CSS_PATH = "yatzy.tcss"
    BINDINGS = [
        Binding("space", "roll", "Roll"),
        Binding("1", "hold(0)", "Hold", key_display="1-5"),
        Binding("2", "hold(1)", "Hold 2", show=False),
        Binding("3", "hold(2)", "Hold 3", show=False),
        Binding("4", "hold(3)", "Hold 4", show=False),
        Binding("5", "hold(4)", "Hold 5", show=False),
        Binding("enter", "score", "Score"),
        Binding("n", "new_game", "New game"),
        Binding("q", "quit", "Quit"),
    ]

    def __init__(self):
        super().__init__()
        self.d = [0, 0, 0, 0, 0]
        self.h = [False, False, False, False, False]
        self.r = 3
        self.sc = {}
        self.turn = 1
        self.msg = ""

    def compose(self) -> ComposeResult:
        yield Header()
        with Horizontal(id="main"):
            with Vertical(id="left"):
                with Horizontal(id="dice"):
                    for i in range(5):
                        yield Static(id="die" + str(i), classes="die")
                yield Static(id="info")
                yield Static(id="status")
            yield DataTable(id="scorecard", cursor_type="row", zebra_stripes=True)
        yield Footer()

    def on_mount(self):
        t = self.query_one(DataTable)
        t.border_title = "Scorecard"
        t.add_column("Category", key="cat", width=15)
        t.add_column("Score", key="score", width=5)
        t.add_column("Possible", key="possible", width=8)
        for c in cats[:6]:
            t.add_row(c, "", "", key=c)
        t.add_row(Text("Sum", style="bold"), "", "", key="Sum")
        t.add_row(Text("Bonus", style="bold"), "", "", key="Bonus")
        for c in cats[6:]:
            t.add_row(c, "", "", key=c)
        t.add_row(Text("Total", style="bold"), "", "", key="Total")
        t.focus()
        self.msg = "Press space to roll the dice."
        self.show()

    def new_game(self):
        self.d = [0, 0, 0, 0, 0]
        self.h = [False, False, False, False, False]
        self.r = 3
        self.sc = {}
        self.turn = 1
        self.msg = "A new game. Press space to roll the dice."
        self.query_one(DataTable).move_cursor(row=0)
        self.show()

    def action_new_game(self):
        self.new_game()

    def action_roll(self):
        if self.r == 0:
            self.msg = "No rolls left: choose a category and press enter."
            self.show()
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
        self.show()

    def action_hold(self, i):
        # you can only hold after the first roll
        if self.r == 3:
            self.msg = "Roll the dice first."
        elif self.r == 0:
            self.msg = "No rolls left: choose a category."
        else:
            self.h[i] = not self.h[i]
            self.msg = ""
        self.show()

    def calc(self, c, d):  # noqa: C901
        # count the dice
        n = [0, 0, 0, 0, 0, 0, 0]
        for x in d:
            n[x] = n[x] + 1
        if c == "Ones":
            return n[1] * 1
        elif c == "Twos":
            return n[2] * 2
        elif c == "Threes":
            return n[3] * 3
        elif c == "Fours":
            return n[4] * 4
        elif c == "Fives":
            return n[5] * 5
        elif c == "Sixes":
            return n[6] * 6
        elif c == "One pair":
            for v in range(1, 7):
                if n[v] >= 2:
                    return v * 2
            return 0
        elif c == "Two pairs":
            p = []
            for v in range(1, 7):
                if n[v] >= 2:
                    p.append(v)
                if n[v] >= 4:  # bug
                    p.append(v)
            if len(p) >= 2:
                return p[-1] * 2 + p[-2] * 2
            return 0
        elif c == "Three of a kind":
            for v in range(6, 0, -1):
                if n[v] >= 3:
                    return v * 3
            return 0
        elif c == "Four of a kind":
            for v in range(6, 0, -1):
                if n[v] >= 4:
                    return v * 4
            return 0
        elif c == "Small straight":
            if n[1] == 1 and n[2] == 1 and n[3] == 1 and n[4] == 1 and n[5] == 1:
                return 15
            return 0
        elif c == "Large straight":
            if n[2] == 1 and n[3] == 1 and n[4] == 1 and n[5] == 1 and n[6] == 1:
                return 20
            return 0
        elif c == "Full house":
            if 3 in n and 2 in n or 5 in n:  # bug
                return sum(d)
            return 0
        elif c == "Chance":
            return sum(d)
        elif c == "Yatzy":
            if 5 in n:  # is this bug?
                return 50
            return 0

    def action_score(self):  # noqa: C901
        t = self.query_one(DataTable)
        c = cats[0]
        row = t.cursor_row
        # the rows Sum and Bonus are between the sections
        if row < 6:
            c = cats[row]
        elif row == 6 or row == 7 or row == 17:
            self.msg = "Choose a category, not a sum."  # bug?
            self.show()
            return
        else:
            c = cats[row - 2]
        if self.r == 3:
            self.msg = "Roll the dice first."
            self.show()
            return
        if c in self.sc:
            self.msg = c + " is already used. Choose another category."
            self.show()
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
        self.show()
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
            self.push_screen(EndScreen(tot, u, u > 63))

    def on_data_table_row_selected(self, event):
        self.action_score()

    def show(self):  # noqa: C901
        for i in range(5):
            w = self.query_one("#die" + str(i), Static)
            txt = Text()
            if self.h[i]:
                st = "bold yellow"
            elif self.d[i] == 0:
                st = "grey50"
            else:
                st = "bold white"
            txt.append("╭─────────╮\n", style=st)
            for line in faces[self.d[i]]:
                txt.append("│" + line + "│\n", style=st)
            txt.append("╰─────────╯\n", style=st)
            if self.h[i]:
                txt.append("   HELD    ", style="bold black on yellow")
            else:
                txt.append("     " + str(i + 1) + "     ", style="grey50")
            w.update(txt)
            w.set_class(self.h[i], "held")
        t = self.query_one(DataTable)
        u = 0
        tot = 0
        for c in cats:
            if c in self.sc:
                t.update_cell(c, "score", Text(str(self.sc[c]), style="bold"))
                t.update_cell(c, "possible", "")
                tot = tot + self.sc[c]
                if c in cats[:6]:
                    u = u + self.sc[c]
            else:
                t.update_cell(c, "score", "")
                if self.r < 3:
                    p = self.calc(c, self.d)
                    t.update_cell(c, "possible", Text(str(p), style="green" if p > 0 else "grey50"))
                else:
                    t.update_cell(c, "possible", "")
        t.update_cell("Sum", "score", Text(str(u), style="bold"))
        t.update_cell("Sum", "possible", Text(str(u) + "/63", style="grey50"))
        if u > 63:
            t.update_cell("Bonus", "score", Text("50", style="bold green"))
            tot = tot + 50
        else:
            t.update_cell("Bonus", "score", "")
        t.update_cell("Total", "score", Text(str(tot), style="bold yellow"))
        if self.turn > 15:
            info = "Game over"
        else:
            info = (
                "Round "
                + str(self.turn)
                + " of 15     Rolls "
                + "● " * self.r
                + "○ " * (3 - self.r)
            )
        self.query_one("#info", Static).update(info)
        self.query_one("#status", Static).update(self.msg)

    def old_bonus(self):  # bug?
        u = 0
        for c in cats[:6]:
            u = u + self.sc.get(c, 0)
        return u >= 63 and 50 or 0  # what is the actual return type?
