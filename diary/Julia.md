# Diary: Julia

A few lines after each work session, newest entry at the bottom. Copy the template for each new entry.

## 2026-12-09: writing the characterisation tests

**Phase:** 2

**What I did:**

Worked on the creating the following characterisation tests:

`test_possible_column_after_a_roll()`
`test_bonus_at_exactly_63()`
`test_held_dice_keep_their_value()`
`test_scoring_bf_first_roll_is_refused()`
`test_scoring_bf_roll_in_next_round_is_refused()`
`test_bonus_at_exactly_63()`


**What we decided together, and why:**

After analising the game behaviour together, we came up with some ideias of what areas of the game that should have it tested. As Beatrice mentioned on her diary, we divided it evenly so we all could learn to write characterisation tests and learn how to use the helper.

**What went wrong, and what I learned:**

At first, It was also complicated to understand how could I take the advantage of using the `helper.py`. I sometimes struggled to understand how to simulate a game using `play()` function, especially how to provide dice values and combine with actions in difference scenarios. But it became clearer after few hours of practice. 

Also I had a situation where I wanted to verify two messages in the same test and realised that the test would only verify the last one. So the solution was creating two different tests (`test_scoring_bf_first_roll_is_refused()`
`test_scoring_bf_roll_in_next_round_is_refused()`).

Code formatting was also something i wasn't paying much attention until i had to run `uv run poe check` before pushing my changes to the git repo. Ruff was a very useful tool in fixing these formating issues, especially regarding indentation and spacing.

I also learned that in characterisation tests we are supposed to write tests taking into account the current behaviour of the program, rather than expected behaviour. Some of my tests covered areas where we found bugs, so I had to change the expected value to the value that we knew it was incorrect. That could be also handled by using `xfail`, in which my group used in other tests to test the correct behaviour while signalling that the test is expected to fail.

**Commits:** f7a8380,95b1315, 9528ccf, 432f337, a9e255d


## 2026-12-10: to be written

**Phase:** 3

**What I did:**




**What we decided together, and why:**


**What went wrong, and what I learned:**


**Commits:** c400756
-->

