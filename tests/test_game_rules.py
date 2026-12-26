"""Unit tests of the rules in Game (scoring, rounds, sums and bonus), without the user interface."""

# Test list:
# Scoring a category:
#   [ ] Scoring before the first roll is refused
#   [ ] Scoring before the first roll shows "Roll the dice first."
#   [ ] Scoring after a roll is accepted (returns True)
#   [ ] A category can be scored only once
#   [ ] Scoring a used category shows that it is already used
#   [ ] Scoring a category moves the turn on by one
#   [ ] Scoring 0 points is a sacrifice
# Possible score:
#   [ ] No possible score before the first roll
#   [ ] The possible score after a roll is what the category gives
# Rounds:
#   [ ] The game ends after 15 rounds
# Sums and bonus:
#   [ ] A game can start from a given scorecard
#   [ ] The upper sum adds the six upper categories
#   [ ] An upper sum of exactly 63 gives the bonus (bug)
#   [ ] An upper sum of 62 gives no bonus
