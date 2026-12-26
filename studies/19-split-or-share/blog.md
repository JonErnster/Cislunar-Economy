# Don't build a special lane for urgent jobs

*Jonathan Ernster · December 26, 2026*

"We need a dedicated machine for hot jobs." I've heard it a hundred times, and I get it. You're tired of urgent work getting stuck behind everything else.

![Left: in busy hours the dispatch time grows a little for urgent calls and a lot for low priority calls. Right: in most hours visitors wait longer than citizens in the same hall.](figure.png)

But look at how New York sends ambulances.

## One pool, urgent first

It's mostly one shared pool, and the scariest call goes first. (Some crews have extra training for the really bad ones.) In 2024 that covered 1.60 million calls.

Here's how long it took to get an ambulance assigned, on average:

- **Urgent:** 29 seconds in the quiet hours, 46 in the craziest ones.
- **Low priority:** about 2 minutes when it's quiet, about 16 when it's not.

The city gets three times as many calls and the urgent ones wait 17 seconds longer. The less scary calls soak up the rest. That's the deal, and it's a good one.

## Now look at two lines

Passport control at a big airport: citizens and visitors get counted separately. Same hall, same hour. In 30% of hours, one group waited at least 15 minutes longer than the other. Almost every time, that was the visitors.

There are real reasons for that. Still, when you split a line, you've decided who waits. You might just not have noticed.

## In the shop

Before you rope off a machine for hot jobs, try this:

1. Every machine takes everything.
2. Hot jobs go first.
3. A regular job that's waited too long becomes a hot job.

Don't skip number three. Without it, somebody's little bracket is going to be there at Christmas.

---

*Every number here comes from real public data. Source: [NYC Open Data, EMS Incident Dispatch Data](https://data.cityofnewyork.us/d/76xm-jjuj), and [US Customs and Border Protection, Airport Wait Times](https://awt.cbp.gov/). An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
