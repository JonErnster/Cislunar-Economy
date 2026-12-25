# Where should the next operator go?

*Jonathan Ernster · December 25, 2026*

You've got budget for one more operator. Which shift gets them?

![Left: unmet machine hours against crew for four shifts, with dots at the crew today. Right: crew by shift today and in the best split.](figure.png)

Days, probably. That's where the boss is, that's where people want to work, and that's where everyone was put last time. I made up a shop with 56 operators and four shifts to see if that holds up.

## One more person on days doesn't do much

Each operator you add helps a little less than the one before. My made-up day shift already has 27 people, so one more covers another 1.9 machine hours a day. The same person on nights covers 4.0.

That's twice the help from the same hire.

## Reshuffling everybody? Meh.

Then I had the computer find the perfect split. It beat today's split by 4%. That's real, but it's small, and it means asking people to change their lives around.

A dead simple rule, staffing each shift in proportion to its work, got within a whisker of perfect. So skip the optimizer. Do the division.

I'm glad I ran it, because "the clever answer isn't worth it" is a useful thing to know before you move anyone's shift.

## Rough data is fine here

I worried that nobody has clean enough records to do this. So I tried it with bad estimates, off by 40% in either direction. The plan came out just as good. You need to know which shift is hungriest. You don't need three decimals.

## What I'd do

Leave everyone where they are. Send the *next* hire to the shift that's shortest. Then look at the hours that still don't get covered after a perfect split, which in my shop was most of them. That gap needs more people, or work that can run on its own overnight. No amount of shuffling will touch it.

---

*Every number here comes from made-up data and a script with a fixed seed. Nothing describes a real company, plant or person. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
