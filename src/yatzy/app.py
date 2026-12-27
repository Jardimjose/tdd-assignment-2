"""Yatzy in the terminal."""

from rich.text import Text
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, Vertical
from textual.screen import ModalScreen
from textual.widgets import DataTable, Footer, Header, Static

from yatzy.game import Game
from yatzy.scoring import cats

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
        self.game = Game()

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
        self.game.msg = "Press space to roll the dice."
        self.show()

    def new_game(self):
        self.game.new_game()
        self.query_one(DataTable).move_cursor(row=0)
        self.show()

    def action_new_game(self):
        self.new_game()

    def action_roll(self):
        self.game.roll()
        self.show()

    def action_hold(self, i):
        self.game.hold(i)
        self.show()

    def action_score(self):  # noqa:C901
        t = self.query_one(DataTable)
        row = t.cursor_row
        if row < 6:
            c = cats[row]
        elif row == 6 or row == 7 or row == 17:
            self.game.msg = "Choose a category, not a sum."  # bug?
            self.show()
            return
        else:
            c = cats[row - 2]
        scored = self.game.score_category(c)
        self.show()
        if scored and self.game.turn > 15:  # bug?
            tot, u, bonus = self.game.totals()
            self.push_screen(EndScreen(tot, u, bonus))

    def on_data_table_row_selected(self, event):
        self.action_score()

    def show(self):  # noqa: C901
        self.display_dice()
        self.display_scorecard()
        self.display_round()
        self.query_one("#status", Static).update(self.game.msg)

    def display_dice(self):
        for i in range(5):
            w = self.query_one("#die" + str(i), Static)
            txt = Text()
            if self.game.h[i]:
                st = "bold yellow"
            elif self.game.d[i] == 0:
                st = "grey50"
            else:
                st = "bold white"
            txt.append("╭─────────╮\n", style=st)
            for line in faces[self.game.d[i]]:
                txt.append("│" + line + "│\n", style=st)
            txt.append("╰─────────╯\n", style=st)
            if self.game.h[i]:
                txt.append("   HELD    ", style="bold black on yellow")
            else:
                txt.append("     " + str(i + 1) + "     ", style="grey50")
            w.update(txt)
            w.set_class(self.game.h[i], "held")

    def display_round(self):
        if self.game.turn > 15:
            info = "Game over"
        else:
            info = (
                "Round "
                + str(self.game.turn)
                + " of 15     Rolls "
                + "● " * self.game.r
                + "○ " * (3 - self.game.r)
            )
        self.query_one("#info", Static).update(info)

    def display_scorecard(self):
        t = self.query_one(DataTable)
        u = 0
        tot = 0
        for c in cats:
            if c in self.game.sc:
                t.update_cell(c, "score", Text(str(self.game.sc[c]), style="bold"))
                t.update_cell(c, "possible", "")
                tot = tot + self.game.sc[c]
                if c in cats[:6]:
                    u = u + self.game.sc[c]
            else:
                t.update_cell(c, "score", "")
                p = self.game.possible_score(c)
                if p is not None:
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
