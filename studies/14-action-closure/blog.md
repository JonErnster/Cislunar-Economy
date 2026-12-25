# "Closed" doesn't mean "fixed"

*Jonathan Ernster · December 25, 2026*

The action item says "closed." Everyone nods. Six months later the same problem's back and nobody remembers the first one.

![Left: chance to see a real gain by weeks of follow-up, on the machine and on the whole shop. Right: a gain that fades after the action closes.](figure.png)

I wanted to know how you'd catch that with numbers, so I made up some shop data where I know which fixes worked and which ones faded.

## You're probably looking at the wrong chart

Say you fix one machine out of eight, and it's a good fix. If you watch that machine's own chart for twelve weeks, you'll see the improvement 91% of the time.

If you watch the whole shop's chart? 22%.

The fix is real. It's just buried under seven other machines. So a team looking at the big chart decides its good ideas don't work, which is a sad way to lose good ideas.

Measure where you did the work.

## Fixes fade

Then I took a fix that worked great for eight weeks and slowly slid back to nothing by week 20. The record said closed, full credit. Averaged over forty weeks, the real benefit was 35% of what got written down.

A simple check catches it. Keep a four-week average going after you close. If it sinks more than halfway back to the old level twice in a row, reopen the item. That caught the slide around week 17, before all of it was gone.

It isn't free. On big fixes, it cried wolf on 21% of the ones that were holding up fine. On smaller fixes it cried wolf more than half the time, so I'd save it for the big ones.

## Two dates

If you change one thing about your action list, add two dates to every item that claims a benefit: the day you'll check that it worked, and the day you'll check that it *still* works.

And if something was just a good thing to do, mark it done and claim nothing. That's allowed.

---

*Every number here comes from made-up data and a script with a fixed seed. Nothing describes a real company, plant or person. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
