# You can pull g-force off a launch webcast (if you clean it first)

*Jonathan Ernster · December 25, 2026*

Rocket webcasts put the speed right there on the screen. Read it frame by frame, take the slope, and you've got acceleration. Free telemetry!

![Left: true acceleration with short and long smoothing windows. Right: error against window length for raw and cleaned readings.](figure.png)

Almost. I wanted to know how wrong you'd be, so I invented a launch where I know the exact answer and pretended to read it off a video.

## Rounding isn't your problem

I figured the display rounding to the nearest km/h would hurt. It's nothing. It adds something like 0.0029 m/s² of error over a 16-second window.

## One bad digit is your problem

Software that reads numbers off video gets a digit wrong now and then. Say 3% of frames. If it's the first digit, you're off by thousands. In my example the worst miss was 19,444 m/s, which is a very exciting half second for the crew.

The natural fix is to smooth harder. I had to go all the way to a 48-second window to calm it down, and it was still off by 4.52 m/s².

The better fix takes one line. Compare each reading to the middle value of its neighbors. If it's way off, throw it out. After that I could use a 6-second window and the error dropped to 1.07.

Clean first, smooth second. That's the whole lesson.

## Smoothing eats the peak

This one's sneaky. The true peak was 27.9 m/s². A 48-second window said 22.2. The curve looked lovely and it was a fifth too low. So whenever you quote a peak, say what window you used.

One more thing before you try it. Screen speed is measured against the ground, so you're getting acceleration along the path. What the crew feels is a different number, because gravity's in there too.

It's a great weekend project. Just clean your data before you fall in love with the plot.

---

*Every number here comes from made-up data and a script with a fixed seed. Nothing describes a real company, plant or person. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
