# Your weekly board has too many numbers on it

*Jonathan Ernster · December 25, 2026*

I like a good dashboard. But when a page has thirty numbers on it, people stop looking at the page. I wanted to know how much of that is attention span and how much is plain math.

![Left: regret of three alarm rules against the cost of a late week. Right: two halves of a total move in opposite directions while the total stays flat.](figure.png)

It turns out a lot of it is math.

## The false alarm problem

Take a metric where nothing is going on. A standard three-sigma limit will still flag it about 1.2% of the time. That's fine for one metric. Put 30 on a page and there's a 30% chance that something is flashing red this week for no reason at all. Put four on the page and it drops to 5%.

So the first fix is free. Pick four numbers. Put the rest one click away.

## The slow drift problem

The second thing I tested was how fast a rule catches a real but small change. The usual limit took a median of 12 weeks. A simple rule on the average of the last four weeks took 6. You pay for it with a few more false alarms, 0.9 a year against 0.6. I'd take that trade most days.

## The one that got me

The third test is my favorite. Say you track lost hours by reason code. The coded losses drop 27%. Everybody's happy. But the total didn't move at all, because the hours just slid over into "no code entered."

If you only show the total, you see nothing. If you only show the coded hours, you see a win that didn't happen. Show both, side by side, and it's obvious.

## What I'd do on Monday

1. Write the alarm rule on the page, right beside the number.
2. Cut the front page to about four metrics.
3. If a number has a twin that can hide its losses, show the twin.

None of this takes new software. It takes about an hour and a willingness to delete charts.

---

*Every number here comes from made-up data and a script with a fixed seed. Nothing describes a real company, plant or person. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
