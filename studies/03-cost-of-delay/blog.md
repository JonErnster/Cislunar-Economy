# Oldest first is an expensive habit

*Jonathan Ernster · December 25, 2026*

You've got a pile of stuff waiting on an answer. Which one do you pick up first?

![Left: weekly delay cost for five ways to rank the same jobs. Right: the break-even line between a feeder job and a costly job.](figure.png)

Most of us grab the oldest. It feels fair. I wanted to know what fair costs, so I built a pretend queue with about 140 jobs in it and enough people to handle twelve a week. Then I ran the same jobs through in different orders.

## Oldest first did about as well as a dartboard

Oldest first cost $12.7 thousand a week in delay. Picking at random cost $12.5 thousand. Once I saw it, it made sense. How long something has been sitting tells you nothing about what it costs to let it sit one more day.

## Two costs, one number

Waiting costs you in two ways. There's money tied up in the part, which is small per day. And there's the chance that this job is the one that starves your bottleneck, which is rare and huge.

Add those together, rank by the sum, and the same twelve slots a week cost $3.5 thousand. That's 72% less, and nobody worked harder.

## You can get most of it with a highlighter

The fancy version needs a probability for every job. The cheap version is one question: *does this feed the bottleneck?* Do the yes pile first. That alone got 64% of the savings.

I also tried ruining the inputs. I made every probability guess off by a factor of about three. The savings only slipped from 72% to 69%. You don't need good numbers here. You need roughly the right number of zeros.

## Try it

Next time you open the queue, sort it twice: bottleneck feeders on top, then by dollar value. Keep a maximum age if you've promised people an answer. Just call that what it is, a promise.

---

*Every number here comes from made-up data and a script with a fixed seed. Nothing describes a real company, plant or person. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
