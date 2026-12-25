# Will your tool outlive you?

*Jonathan Ernster · December 25, 2026*

You built a thing. A spreadsheet, a little report, a script that runs on Mondays. People use it. Then you get a new job.

![Left: survival of a tool over 24 months after its builder leaves, for four designs. Right: loss in survival when one property is removed.](figure.png)

How long does it last?

I put together a small model of that, because I build a lot of little things and I'd like them to stick around. With a typical homemade tool, six pieces tied to me personally and one other person who knows it, the odds it's still running two years later came out at 1%.

## Training somebody doesn't save it

I added a second trained person. 2%.

I had to look at that twice. But it makes sense. Training doesn't move the file that lives in *your* folder under *your* login. And it doesn't make anybody miss the report when it stops.

## What does save it

I went in this order:

1. **Get yourself out of it.** Shared folder, shared account, no steps that live in your head. That got it to 19%.
2. **Add an alarm and a second person.** 38%.
3. **Have a meeting that uses it.** 79%.

That last one doubled it. When a regular meeting looks at the thing and says "hey, where's the report?", it gets fixed. When nobody asks, it's already gone. Take the meeting away and you lose about as much as you would by putting three of those personal pieces back.

You can't code that part. You have to go find people who want it.

## The vacation test

Take two weeks off and don't touch it. Whatever breaks is your to-do list.

And if you can't find a single meeting that would miss it, turn it off yourself. That's a kind thing to do. It saves the next person from babysitting something nobody reads.

These are made-up odds, so don't quote me on the exact percentages. The order is what I'd bet on.

---

*Every number here comes from made-up data and a script with a fixed seed. Nothing describes a real company, plant or person. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
