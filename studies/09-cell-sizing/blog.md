# Same machines, three times the wait

*Jonathan Ernster · December 25, 2026*

Here are two machine cells. Same machines, same people, same jobs, same hours. In one, nine out of ten jobs finish in about a week. In the other it takes more than three.

![Left: lead time of one cell as job release becomes less level, formula against simulation. Right: machines needed for a lead time goal with level and lumpy release.](figure.png)

The only thing I changed was how the work showed up.

## Level beats lumpy by a mile

In the good cell, jobs trickle in at an even pace. In the bad one they show up in clumps: nothing for days, then a pile on Monday. The slow end went from 1.06 weeks to 3.27.

A regular capacity check won't see this. Hours needed, hours available, looks fine, both cells pass. That math tells you whether you *can* do the work. It's silent on how long people will wait for it.

## You can buy your way out

I asked how many machines the lumpy cell needs to be as quick as the level one. Six, up from four.

So a release calendar and two machines do about the same job here. One of them is free. Well, free in dollars. Somebody still has to tell the person with six jobs in hand to send one a day.

## You don't need fancy software

There's a formula from the 1960s and 70s that fits in one spreadsheet cell per station. I checked it against a full simulation and it came within 7% at worst. That's plenty for deciding between one mill and two.

If you're setting up a cell, write two things on the wall: how fast we promise, and how evenly the work has to arrive for that promise to hold. When it slips, you'll know which one to look at first.

---

*Every number here comes from made-up data and a script with a fixed seed. Nothing describes a real company, plant or person. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
