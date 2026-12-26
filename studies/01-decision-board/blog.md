# Your weekly board has too many numbers on it

*Jonathan Ernster · December 26, 2026*

Every weekly board I've sat through has the same problem. Something's always red. So I wanted to know how much of that red is just the board being a board.

![Left: the share of weeks with an alarm rises with the number of metrics. Right: in one week the total hardly moved while single airlines moved up to 20 points.](figure.png)

I pulled every flight the big US airlines reported in 2024. That's about 7 million of them. Then I made one weekly number for each of 15 airlines: what share of flights ran late, got canceled or got diverted.

## The alarms are mostly built in

The textbook way to flag a weird week should give you a false alarm about once every seven years. On the real numbers, one airline tripped it in 9% of weeks.

And if your rule is "it moved three points, let's talk about it"? One number trips that in 60% of weeks. Put eight numbers on the page and somebody's explaining something just about every week of the year.

Real numbers have a memory. A bad week tends to follow a bad week, and the textbook math doesn't know that.

## The total can lie to you

My favorite was the week of January 15. The total for all airlines moved -0.8 points. Snooze, right?

Under it, one airline got +20 points worse and another moved -17 the other way. They canceled out. Out of 14 weeks where the total sat still, 13 had an airline moving more than five points.

## What I'd do

- Cut the page to about four numbers.
- Give each one a name and a decision. "If this goes past X, we do Y."
- Show the pieces right beside the total.

If nobody would do anything different when a number turns red, take it off the board. It's just scaring people.

---

*Every number here comes from real public data. Source: [Bureau of Transportation Statistics, airline on-time data for 2024](https://www.transtats.bts.gov/). An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
