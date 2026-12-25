# "Planned" and "unplanned" might be telling you nothing

*Jonathan Ernster · December 25, 2026*

Lots of shops sort their work into planned and unplanned. It sounds so reasonable that I'd never think to check it. So let's check it.

![Left: bootstrap agreement for two to eight groups against a null with no groups. Right: share of lead time variance that each split explains.](figure.png)

A label earns its keep if jobs with the same label act alike. That's something you can measure.

## The test

I made up 2,000 jobs with four real kinds of work hiding inside: repeat jobs, long complicated routes, jobs that go out to vendors, and one-off rare jobs. I also gave each one a planned or unplanned tag that had almost nothing to do with any of that.

Then I asked how much of the lead time each split explains.

- Planned or unplanned: 0.0%.
- Four groups found by a computer: 56%.
- Three questions on an index card: 54%.

Yes, I built the tag to be useless. That's the point of a practice run: you want to see the test catch it. I also fed it a tag that *does* drive lead time and it scored 49%, so the test plays fair both ways.

## The card

The computer found four groups on its own. Then I squeezed that down to three questions anyone could ask:

1. Does a good chunk of the route go to a vendor?
2. Is it more than about 19 steps?
3. Do we make this one a lot?

The card nearly matched the computer. And a person will use a card.

## Don't fool yourself

Clustering software will always hand you groups, even from pure noise. So run it on noise too. In my run, the noise groups fell apart when I reshuffled the data (0.58 at best). The real ones held together (1.00).

If you want to try it at your place, grab a year of jobs, your favorite label, and the lead times. One afternoon will tell you if that label is pulling its weight. If it isn't, you've been steering with it anyway.

---

*Every number here comes from made-up data and a script with a fixed seed. Nothing describes a real company, plant or person. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
