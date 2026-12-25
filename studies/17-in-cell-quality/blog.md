# Ten good parts don't prove much

*Jonathan Ernster · December 25, 2026*

Every time a part leaves the machine for the inspection room, it gets in line. So it's tempting to say: this process is solid, let the operator check it right here.

![Left: how often a feature passes a capability rule but is not capable, for the point estimate and the lower bound. Right: four inspection classes when data are thin.](figure.png)

The usual proof is a capability number, Cpk, of 1.33 or better. I wondered how many parts you need to measure before you can trust that number.

More than ten, it turns out.

## Ten parts, one in six wrong

I made up forty thousand features where I know the truth. With ten parts measured, 16.1% of the ones that passed didn't deserve to.

The sneaky part is that the pass rate looks the same at five parts and at a hundred. Nothing warns you that you're guessing.

## The fix is one line of math

Don't use the number you measured. Use the low end of what it could plausibly be. If *that's* above 1.33, go for it. The mistakes drop from 16.1% to 3.3%.

It's strict. With 50 parts you'd need to see about 1.61 to pass. And if you make small batches of a lot of things, most features don't have enough data to say anything. In my made-up shop only 14% qualified.

## Then the cold shower

I figured fewer features to inspect would mean fewer trips to inspection. Not really. A trip checks several features at once, and you still have to go if even one of them needs it. With four features a trip, freeing up 80% of features gets rid of only 41% of trips.

So flip it around. Don't chase features. Pick one part and one trip, find the two or three features that are keeping it alive, and go collect data on those.

Kill one trip completely. Then pick the next one.

(And if a feature is safety-critical, leave it alone. Some checks deserve a second set of eyes however good the numbers look.)

---

*Every number here comes from made-up data and a script with a fixed seed. Nothing describes a real company, plant or person. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
