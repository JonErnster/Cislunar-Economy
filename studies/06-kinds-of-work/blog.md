# The part name told us almost nothing

*Jonathan Ernster · December 26, 2026*

Ask a shop how long a job takes and you'll hear, "Well, depends on the part." Seems obvious. So I checked it on a real one.

![Left: groups of orders are more stable than groups from shuffled columns. Right: the number of steps explains 50 percent of the variance of lead time, the part name 3 percent.](figure.png)

There's a public log from a machine shop with 225 real orders in it. Every start, every stop, every machine. It's a gold mine if you're a nerd about this, and I am.

## Part name: almost nothing

The part name explained 3% of why some orders took longer than others.

At first it looked like 21%. Then I shuffled the names, just scattered them randomly across the orders, and got 19%. When you've got 43 names and 225 orders, random labels look smart too. That one's worth remembering.

## The boring number won

What did explain it? How many steps the job had.

- Fewer than 6 steps: about 2.3 days
- 6 to 10 steps: about 12.7 days
- 11 or more: about 31.8 days

That one count explained half of the whole spread. I also tried a fancy grouping method on the routes. It got to 24%. The count of steps beat it by a mile.

I think I know why. Every step is another line to stand in. More steps, more lines.

## Use it Monday

Pull your last fifty finished jobs. Two columns: how many steps, how many days. Sort them.

If your shop looks like this one, you've got a quoting rule that fits on a sticky note. And before you trust any label, shuffle it and see if it still looks smart.

---

*Every number here comes from real public data. Source: [Production Analysis with Process Mining Technology, 4TU.ResearchData](https://doi.org/10.4121/uuid:68726926-5ac5-4fab-b873-ee76ea412399), Dafna Levy, 2014. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
