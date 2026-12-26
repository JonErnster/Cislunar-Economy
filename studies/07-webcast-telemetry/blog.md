# You can pull acceleration off a launch webcast (if you clean it first)

*Jonathan Ernster · December 26, 2026*

You know the speed number in the corner of a launch webcast? It turns out you can get the rocket's acceleration out of it. You just can't do it the obvious way.

![Left: the change of speed of one launch with three smoothing windows. Right: jitter falls and the lost peak rises as the window gets longer.](figure.png)

The obvious way is to subtract each reading from the next one. You get a hairy mess. The screen rounds to whole kilometers per hour, so the number sits still, then jumps, then sits still.

## The fix is a window

Take a few seconds of readings, draw the best straight line through them, and use its slope. Slide it along. Done.

The whole question is how many seconds. Somebody's shared the readings from a bunch of public launches, so I tried it on 44 of them.

- **Half a second:** still jumpy.
- **Four seconds:** 24 times calmer, and you can still see the engines throttle down.
- **48 seconds:** beautifully smooth, and 9% of the peak is gone.

That last one's the trap. The longer the window, the prettier the chart, and the less of the launch is left in it.

## So, four to eight seconds

That's what I'd use here. For your own data, start short and keep doubling. When something real disappears, back up one.

I think about this with shop sensors all the time. Someone averages a signal over an hour because the chart looks cleaner, and the ten-second spike that broke the tool never shows up.

One honest note: this is how fast the number on the screen changes. A person riding along would feel something different, since they'd feel gravity too. Lucky them.

---

*Every number here comes from real public data. Source: [Telemetry-Data](https://github.com/shahar603/Telemetry-Data), readings from public launch webcasts. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
