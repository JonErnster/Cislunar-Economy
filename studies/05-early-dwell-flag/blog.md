# There's no magic day when a quiet job goes bad

*Jonathan Ernster · December 26, 2026*

I had a theory. If a job goes quiet for four days, it's in trouble, and if you catch it on day four you can save it. I liked that theory a lot.

![Left: the share of requests that are still open by day for four kinds of request. Right: a list ranked on day four finds the long waits only a little faster than chance.](figure.png)

Then I tested it on real requests to New York City's parks department. Fallen trees, broken benches, all of it. 138,406 requests in 2024.

## There's no cliff

After one day, 52% of the ones still open went on to sit past 90 days. After four days, 59%. After a week, 63%. After a month, 81%.

It just climbs. Day four isn't special. Neither is any other day. Sorry, theory.

## The kind of job is the whole story

Here's who's still open after 90 days:

- Someone's breaking a park rule: 1%
- Maintenance: 26%
- Damaged tree: 28%
- "Please plant a new tree": 98%

I built a score that also used the borough and the details. It barely beat just knowing what kind of request it was.

So a single "nothing's happened in four days" alarm would scream about nearly every new tree in the city. And everyone would learn to ignore it by Thursday.

## What works better

Give each kind of work its own clock. Look at your last hundred finished jobs of that kind and find the age that only one in five ever reached. That's the flag.

A fallen tree at three weeks? Go look. A new tree at three weeks? It's fine. It's a tree.

---

*Every number here comes from real public data. Source: [NYC Open Data, 311 Service Requests](https://data.cityofnewyork.us/d/erm2-nwe9), Department of Parks and Recreation. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
