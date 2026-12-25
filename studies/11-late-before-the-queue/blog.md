# A quarter of the jobs were late before we started

*Jonathan Ernster · December 25, 2026*

Suppose a job lands on your floor today and it was due last Tuesday. How fast do you have to be?

![Left: share of late jobs for six cases. Right: share that finishes late against slack at entry, with jobs that enter late in orange.](figure.png)

There's no right answer. It's late. It was late when it got there. And it's going to count against your on-time number anyway.

I got curious about how much of a bad on-time score can come from that alone, so I simulated a shop.

## The perfect shop still misses

I set it up so a quarter of the jobs show up already past due. With normal queues, 41.4% of jobs finished late. Then I gave the shop superpowers. No queues, no waiting, every job starts the second it arrives.

It still ran 25.2% late.

That's the floor. No schedule on earth beats it.

## What helps

- **Capping how many jobs are open:** nothing. They just wait at the door instead.
- **Running 20% faster:** about eleven points better. Real, and expensive.
- **Getting every job in ten days before it's due:** about eight points.
- **Getting every job in thirty days early:** down to 10.0% late.

The biggest lever isn't even in the building. It's the calendar of whoever sends the work.

I was worried the early jobs would clog things up for everyone else. They didn't. Jobs that were already on time did about the same.

## Split the score

If I ran this shop, I'd stop reporting one number. I'd report two: how many jobs *arrived* with no chance, and how many of the rest we let slip. The first goes to the people who release the work. The second one's ours.

Then each side has something it can fix, and you can retire the argument you've been having every month.

Your quarter will be a different number, of course. It takes about ten minutes to count: entry date, due date, subtract. Go look. I'd want to know.

---

*Every number here comes from made-up data and a script with a fixed seed. Nothing describes a real company, plant or person. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
