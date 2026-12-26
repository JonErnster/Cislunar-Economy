# Ten good parts don't prove much

*Jonathan Ernster · December 26, 2026*

Ten parts in a row, all good. Can we let the operator check their own work now?

![Left: the share of the next 100 units outside the limits falls from 9 to 1 percent as the first sample grows. Right: the wait before inspection in a real shop, from minutes to days.](figure.png)

I'd love to say yes. The trip to inspection's a killer. In one real shop's records, an order sat an average of 19 hours waiting for a check that takes about 75 minutes.

But ten parts is a small promise.

## I checked it on real measurements

There's a public set of readings from a semiconductor plant: 1,567 units in a row, hundreds of sensors. So I played a game. Look at the first ten. Set your limits the normal way. Then see how many of the next hundred land outside.

It should be about a quarter of one percent. It was 5.4%.

With a hundred units to learn from, it dropped to 1.2%. Better. Still four times what the book says, because real machines drift.

## There's a fix for small samples

It's called a tolerance factor. Fewer parts, wider allowance. For ten parts you use about 5.2 sigmas where you'd normally use 3. That took the misses from 5.4% down to 1.9%.

If your part still fits the drawing with that wide allowance, great. You've got room, and ten parts might really be enough. If it doesn't fit, you don't know yet. Go make thirty.

## My rule

- Easy features with lots of room: let the cell check them now.
- Tight ones: get to 30 or 50 parts first.
- Everybody keeps checking one now and then, forever. Things drift.

You don't have to move all of quality into the cell. Move the easy half, and give everyone back a day.

---

*Every number here comes from real public data. Source: [SECOM, UCI Machine Learning Repository](https://doi.org/10.24432/C54305), McCann and Johnston, and the [4TU production log](https://doi.org/10.4121/uuid:68726926-5ac5-4fab-b873-ee76ea412399), Dafna Levy. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
