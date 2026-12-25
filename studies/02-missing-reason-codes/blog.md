# The most important downtime code is the blank one

*Jonathan Ernster · December 25, 2026*

Machines are great at telling you *when* they stopped. They're terrible at telling you *why*. For that you need a person to pick a code from a list, and at 2 a.m. nobody's picking codes from a list.

![Left: accuracy of three fill rules as tested and in truth. Right: the no-operator share that each method reports against the true share.](figure.png)

So you end up with a pile of blanks. I built a fake plant where I know the real answer, then deleted codes the way real life deletes them: more on nights, more on long stops, more when nobody's standing there. About 68% of the stopped time ended up blank.

## Throwing out the blanks

The easy move is to ignore blank rows and chart the rest. In my fake plant, that says 39% of stop time had no operator. The real number was 61%.

Think about why. When there's no operator, there's no one to enter "no operator." The blank *is* the answer a lot of the time.

## Filling in the blanks

The next move is to guess from nearby codes. I tested three rules the normal way: hide some codes you do have, guess them, see how you did. They looked wonderful, 100%, 91% and 78%.

Then I checked them on the real blanks. They got 95%, 54% and 35%. The first rule holds up. The third is worse than a coin flip. The test only ever hid codes somebody had bothered to enter, so it never saw the hard ones.

## Asking five questions

Here's the cheerful part. The blank time piles up in a few long stops. If you hand each shift a card with its five longest blank stops and ask "what happened here?", you cover 72% of what's missing. The estimate lands at 62%, right beside the truth.

Five questions. That's the whole system.

So: use the one safe rule, put the blank share right on the chart where everyone can see it, and ask a person about the big ones.

---

*Every number here comes from made-up data and a script with a fixed seed. Nothing describes a real company, plant or person. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
