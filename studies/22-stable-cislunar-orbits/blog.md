# Where can you park near the Moon?

*Jonathan Ernster · December 26, 2026*

Say you've got something to leave near the Moon. A fuel depot, a relay, a box of spare parts. Where do you put it so it's still there next month?

![Left: the paths of CAPSTONE and Artemis I around the Moon. Right: the stability index of four orbit families against their period.](figure.png)

NASA's Jet Propulsion Laboratory keeps a public catalog of orbits that repeat themselves around the Earth and Moon. I went through 52,228 of them with one question: if you're a tiny bit off, does it stay a tiny bit, or does it blow up?

## Three kinds of parking

**The garage.** Big loops around the Moon, going backward. They're called distant retrograde orbits, and every single one in the catalog is stable. Artemis I rode one for about 5.9 days in 2022.

**The metered spot.** The long, skinny halo orbit that nearly brushes the Moon. A small error doubles in about 6 days, so you give it a nudge now and then. That's the one NASA's little CAPSTONE spacecraft tried out.

**The highway shoulder.** Orbits around L1, the balance point between here and there. An error can double in a day. Great for passing through. Don't leave your stuff there.

## The part that got me

The catalog uses a cartoon version of space. The Moon goes in a perfect circle and there's no Sun.

So I pulled CAPSTONE's real track and timed its laps. The catalog says 6.56 days. The real spacecraft averaged 6.56.

Some laps ran a few hours long or short, because the real Moon isn't on a perfect circle. But the average was dead on. The team was steering to hold it there, sure. Still, the cartoon told them where to aim. I sat there grinning at that for a while.

---

*Every number here comes from real public data. Source: NASA/JPL [Three-Body Periodic Orbits](https://ssd.jpl.nasa.gov/tools/periodic_orbits.html) and [Horizons](https://ssd.jpl.nasa.gov/horizons/). An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
