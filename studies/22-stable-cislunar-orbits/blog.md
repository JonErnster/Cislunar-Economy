# Where can you park near the Moon?

*Jonathan Ernster · December 25, 2026*

Say you want to leave something near the Moon. A little relay satellite, a tank of propellant. You'd like it to still be there next month without burning fuel to hold it in place.

![Left: four orbit families in the rotating Earth-Moon frame. Right: stability index against period, where one is stable.](figure.png)

Turns out some spots are like the bottom of a bowl and some are like the top of a hill. I wrote a small program to tell which is which.

## The tops of hills

The famous spots are L1 and L2, where the Earth's pull and the Moon's pull and the spin of it all balance out. They sound like perfect parking. They're the worst of the bunch. Around L1, a small mistake doubles about every 1.1 to 2.1 days. You'd be steering constantly.

## The gentle slope

Then there's a long, skinny loop called a near-rectilinear halo orbit. It dips close to the Moon and swings way back out, about once a week. The one I computed takes 6.70 days. Mistakes still grow, but it takes about 4.9 days or more for one to double. A small nudge each lap does it.

NASA flew a small spacecraft called CAPSTONE there to try it out.

## The bowl

The last family circles the Moon backwards, far out. In my run, mistakes on those orbits didn't snowball at all. Artemis I used one in 2022.

If you've got something that needs to sit for a long time, that's your spot. The catch: a place that's easy to stay in is also harder to get in and out of.

## Try it yourself

The whole thing is one Python file, using nothing but numpy and public constants. Each orbit closes back on itself to within a few meters after a trip of days or weeks, which never stops being satisfying.

It's a simplified solar system, with no Sun pulling on things and a perfectly round orbit for the Moon. Great for learning. Please don't fly on it.

If you like pictures better than eigenvalues, go play with the [Earth, Moon and Mars atlas](https://jonernster.github.io/Cislunar-Economy/) in this same repo.

---

*This one uses real physics and public constants only. It describes no company, vehicle or program. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
