# Will your tool outlive you?

*Jonathan Ernster · December 26, 2026*

Somewhere at your work there's a spreadsheet, or a script, or a little app that one person built. Everybody leans on it. What happens when they leave?

![Left: 74 percent of packages with no users survived five years, 99 percent with more than 20. Right: use by others and a recent release have the largest link with survival.](figure.png)

I wanted to know which tools actually make it. R, the stats language, has a public library with thousands of small tools, mostly built by a few people each. If one breaks and nobody fixes it, it gets pulled. So you can see who lived.

I took all 17,120 from January 2021 and checked five years later. 79% were still there.

## What the survivors had

**Somebody else was using it.** That was the big one. If no other tool in the library used it, 74% made it. With just one user, 85%. With more than 20, 99%.

**It had been touched lately.** A release in the past year was worth about +13 points.

Had both? 94% survived. Had neither? 68%.

## What didn't help much

A place to report bugs: +3 points. More than one author: +4. Automated tests: nothing I could see.

I like tests. I'll keep writing them. They just don't make anyone care that the thing broke.

## If you built the thing

You'd think the answer's a big handover document. I'd do this first: get a second person using it every week, for their own work. Then have them change something in it while you're still around to laugh with them about it.

A tool stays alive because somebody would miss it. Go find that somebody.

---

*Every number here comes from real public data. Source: [crandb, the release history of CRAN](https://crandb.r-pkg.org/), METACRAN project. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
