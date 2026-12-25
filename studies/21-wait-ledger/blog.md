# Write down when it got in line

*Jonathan Ernster · December 25, 2026*

Your system knows when a job started and when it stopped. Ask it when the job got in line and you'll get a blank look.

![Left: mean wait of a job in each queue and in moves. Right: lead time against the number of open jobs allowed, from order and from release.](figure.png)

That one missing timestamp is why nobody can answer "where does the time go?" All you can say is that it wasn't being worked on. It's a leftover. And nobody owns a leftover.

## One scan

So I simulated a little shop with four stations, and added a single scan: *I'm here now, waiting.*

Before the scan: jobs take 14.7 days, 74% of that is waiting. Interesting, and useless.

After the scan: 53% of the waiting happens in front of the mill.

Oh. Okay. Let's go talk about the mill.

## You don't need a year of data

I pulled random samples to see how few jobs you'd need. Ten jobs found the worst line 97% of the time. Thirty found it every time. That's a clipboard and a couple of weeks.

It even checks itself. Count the jobs in line, then multiply how fast they arrive by how long they wait. The two should match. In my shop both came out to 5.0. If yours don't match, somebody's skipping scans.

## Careful with the victory lap

Then I tried the popular fix: only let so many jobs onto the floor. With a cap of 12, time on the floor dropped from 15.7 days to 12.0. Party time!

But from the day the *customer ordered*, it went from 15.7 to 21.5.

The waiting didn't leave. It moved to the parking lot. If you measure from the day you release the job, you'd never see it.

Caps are good for other reasons. Just keep the order date on the chart.

If you try one thing this week, tape a sheet to your busiest machine and have people write down when each job shows up. Come back in ten jobs.

---

*Every number here comes from made-up data and a script with a fixed seed. Nothing describes a real company, plant or person. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
