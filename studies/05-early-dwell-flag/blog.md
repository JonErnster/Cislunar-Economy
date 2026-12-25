# The day a quiet job becomes a problem

*Jonathan Ernster · December 25, 2026*

Every shop has a few jobs that go quiet. Nobody touches them, nobody writes anything down, and three weeks later someone asks where that part is.

![Left: share of jobs still silent over time for three kinds of next step. Right: share of the long-wait days that a ranked list holds.](figure.png)

I wanted to know how early you could spot them, so I made up 30,000 quiet spells and went looking.

## A few jobs eat half the time

Quiet spells of 20 days or more were only 8% of the total. They held 48% of the quiet days. The typical spell was over in 3 days. So if you want lead time back, you don't fix every wait. You catch the few that go long.

## Day four

I put the flag on day four. By then most healthy jobs have moved again. Of the ones still sitting, about one in six is headed for a long one.

You can do better by asking what the job is waiting *for*. Waiting on a machine? 10% go long. Waiting on an outside vendor? 35%.

## The card did as well as the model

I fitted a proper statistical model. Then I made a little points card: a few points for the kind of next step, a couple if it's a first-time step, one if it's on hold, one if it's stalled before. You could do it on a sticky note.

They tied, 0.69 to 0.69. I love it when that happens.

## It's wrong a lot, and that's okay

The top tenth of the list holds 41% of the really painful days. But about two out of three jobs on it would've moved without you. So keep the action small. Walk over and ask, "What's this one waiting on?" That costs a minute. If your flag triggers a meeting, you'll hate your flag by Friday.

One caution. If you look only at jobs that are quiet *today*, the typical wait looks like 18 days instead of 3, because long ones are easier to catch in a snapshot. Both are true. Just say which one you're showing.

---

*Every number here comes from made-up data and a script with a fixed seed. Nothing describes a real company, plant or person. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
