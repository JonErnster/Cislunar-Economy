# 364,812 installs, and nothing's built on it

*Jonathan Ernster · December 26, 2026*

You share a little tool at work. A few weeks later someone says, "It's got fifty installs!" High five.

![Left: installs against the number of other packages that use each package. Right: for 63 of the 100 most installed packages, a person asked for less than 10 percent of the installs.](figure.png)

But what did those fifty people *do* with it?

I went to a place with real numbers. Homebrew is how a lot of developers install software on their Macs, and it publishes its counts. 82 million installs in 90 days, across 8,296 packages.

## Most installs weren't anyone's idea

Somebody typed the package's name in only 34% of those installs. The rest just came along for the ride, because some other package needed them.

In the top 100, 63 packages were almost never asked for by name.

## Two kinds of popular

**pipx** got 364,812 installs. People asked for it basically every time. Number of other packages built on it: 0.

**certifi** got 284,466. Hardly anyone asked for it. Number of packages built on it: 257.

Pretty close on the install chart, and they're completely different stories. One's a tool people love. The other's a brick in everybody's wall.

And 82% of packages have nothing else in the library built on them at all. Plenty of those are great! They just aren't bricks.

## What to count instead

If you're sharing scripts or templates or AI skills with your team, skip the install number and ask two questions:

1. Did anyone go looking for it?
2. Did anyone build something on top of it?

The second one's my favorite. When somebody takes your thing and makes a better thing, that's an idea moving. One of those beats fifty installs.

---

*Every number here comes from real public data. Source: [Homebrew formulae and analytics](https://formulae.brew.sh/analytics/), 90 days to December 26, 2026. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
