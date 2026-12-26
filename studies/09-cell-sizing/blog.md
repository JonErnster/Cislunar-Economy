# The queue math explained a tenth of the wait

*Jonathan Ernster · December 26, 2026*

If you've taken an operations class, you've met the formula. Machine gets busy, line gets long. Know the utilization and the variation and you can predict the wait.

![Left: the measured wait against the wait from the formula for ten stations; most points are far above the line. Right: busy stations do not have the longest waits.](figure.png)

I love that formula. So I took it to a real machine shop's records to see how it did.

It explained about 11% of the waiting.

## Where it went wrong

The math says the longest waits should be at the busiest machines. Here's what the log said:

- The **busiest** machine was running 53% of the time. Average wait: 21 hours.
- **Lapping** was running 26% of the time. Average wait: 66 hours.

The formula figured lapping should have about a 1.1-hour line.

So jobs weren't waiting because the machine was tied up. The machine was sitting there, free, and the job was sitting there too. Waiting on what? The log doesn't say. Could be a person. Could be the rest of the batch, a tool, an inspector. Could be that nobody was in a hurry.

## Why I care

Picture the meeting. "Lapping's our bottleneck, jobs sit there for days, we should buy another lapping machine." It sounds so reasonable! And it might save you an hour.

Before anyone buys a machine to fix a wait, check one thing: was the machine we've got actually busy while the job sat there? If it was, buy the machine. If it wasn't, go stand next to a waiting job and ask what it's waiting for.

---

*Every number here comes from real public data. Source: [Production Analysis with Process Mining Technology, 4TU.ResearchData](https://doi.org/10.4121/uuid:68726926-5ac5-4fab-b873-ee76ea412399), Dafna Levy, 2014. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
