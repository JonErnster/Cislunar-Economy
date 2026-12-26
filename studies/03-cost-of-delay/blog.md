# Oldest first is an expensive habit

*Jonathan Ernster · December 26, 2026*

When there's a pile of late stuff, most of us grab the oldest thing. It feels fair. It feels responsible. I do it too.

![Left: the share of dollar-days of delay against the share of projects on the list, for three orders. Right: the first 10 percent of the list holds 69 percent by budget and 16 percent by age.](figure.png)

So I checked it on something real: 1488 construction projects run by New York City, worth about $72.1 billion. Over one year, 61% of them slipped.

## A quick way to price a delay

Take the budget and multiply it by the days it slipped. A $10 million project that's 10 days late costs 100 million "dollar-days." It's crude, and it's a lot better than nothing.

Then I asked: what if I only had time to look at one project in ten?

- Start with the **oldest**: you'd catch 16% of the cost.
- Start with the **biggest budget**: you'd catch 69%.

I ran the year before too. 7% against 85%.

## Old doesn't mean in trouble

This part surprised me. Age told me nothing about who'd slip next. The oldest projects slipped 218 days on average. Everybody else slipped 217.

Meanwhile the money's incredibly lopsided. A tenth of the projects hold 76% of the budget, so sorting by dollars gets you most of the way with one column and zero math.

## The fair part

If you only ever chase the big ones, somebody's little job sits at the bottom forever. So save a slot. Four big ones, then one old one.

Next time you've got a late list, add a dollar column and sort by it once. If the top of the page doesn't change, great, you've lost two minutes.

---

*Every number here comes from real public data. Source: [NYC Open Data, Capital Projects Dashboard](https://data.cityofnewyork.us/d/fb86-vt7u), Mayor's Office of Operations. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
