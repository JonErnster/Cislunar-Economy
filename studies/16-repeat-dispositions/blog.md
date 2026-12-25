# If you've accepted it three times, change the drawing

*Jonathan Ernster · December 25, 2026*

A part comes in a hair out of tolerance. Engineering looks, says it's fine, use it. Next month, same feature, same hair, same answer. The month after that? You know.

![Left: events that a catalog of past acceptances covers and its wrong accepts on drifting features. Right: weekly nonconformances with and without a third-strike rule.](figure.png)

Every one of those is a good decision. Put together, they're a bad one.

## The tempting shortcut

If we always say yes, why not keep a list and wave these through?

I tested that on a pile of fake quality records. After three yeses in a year, the next one gets an automatic yes. Overall it was wrong only 4.4% of the time. Sounds great.

But there are two stories hiding in there. Sometimes the tolerance is just tighter than it needs to be. On those, the list was wrong about 1.2% of the time. And sometimes the process is slowly wandering off. On those it was wrong 26% of the time.

From the outside they look exactly the same. A wandering process gives you a lovely track record right up until it doesn't.

## Third strike

So here's the other idea. The third time you accept the same thing in a year, somebody has to make a real decision:

- Change the drawing.
- Change the process.
- Or write down why you can't, and sign it.

What you can't do is shrug and accept it again.

In my model that got rid of 29% of all the quality events, as long as the fix took about eight weeks. Drag it out to half a year and it's still 23%.

I like it because you don't have to know up front which story you're in. Making the decision forces somebody to go find out.

## Start with a sort

Pull a year of acceptances. Sort by part and feature. Look at the top ten. I'd bet you already know a few of them by heart.

---

*Every number here comes from made-up data and a script with a fixed seed. Nothing describes a real company, plant or person. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
