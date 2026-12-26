# Half the distracted drivers vanished in one month

*Jonathan Ernster · December 26, 2026*

If you looked at one column of New York's crash data, you'd think the city fixed distracted driving in April 2025. The share of crashes blamed on it went from 24% to 12%. In about a month!

![Left: in April 2025 the code Unspecified fell to near zero, Does Not Apply rose to about 60 percent, and driver inattention halved. Right: with both columns the share of inattention stays the same.](figure.png)

It didn't happen.

## What did happen

It sure looks like somebody changed the form.

I went through 565,303 crash records. For years, about a quarter of them said "Unspecified" for the first car. Then in April 2025 that code nearly disappeared, and "Does Not Apply" shot up from nothing to 61%.

So I checked the second car's column too. If either driver was marked distracted, I counted the crash. Before: 26%. After: 25%.

Same roads, same phones. The answer had just moved over one column.

## The blanks weren't random either

Before the change, crashes with injuries had a blank reason 21% of the time. Without injuries, 28%. In Queens it was 22%, in Brooklyn 33%.

That's why "we just drop the blanks" is risky. The ones you're dropping are different from the ones you're keeping.

## Try this on your own codes

1. Put the blank share on the chart, right next to the reasons.
2. When something jumps in a single month, go ask who touched the form.
3. If a quarter of it is blank, give a range. "Somewhere between 24 and 50 percent" sounds weaker. It's also true.

I love a good Pareto chart. I just want one bar on it labeled "we don't know."

---

*Every number here comes from real public data. Source: [NYC Open Data, Motor Vehicle Collisions](https://data.cityofnewyork.us/d/h9gi-nx95), New York City Police Department. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
