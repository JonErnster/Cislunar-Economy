# I tried to fix the airport line with a better schedule

*Jonathan Ernster · December 26, 2026*

I had this one all planned out. Take the public records from passport control at six big US airports, move the officers to smarter hours, watch the line melt. I'd look like a genius.

![Left: booths open by hour at one terminal, as used and as moved by the model. Right: the estimated wait hardly changes at six terminals.](figure.png)

It saved about 23 seconds.

## What I tried

The government publishes every hour: how many people came through, how many booths were open, how long they waited. That's 39 million passengers in 2024 at just the six terminals I picked. The average wait was 26 minutes.

I taught a model how the wait grows as each booth gets busier. Then I had it search every possible way to spread the same booth hours across the day.

On days it hadn't seen, the wait went from 25.3 minutes to 24.9.

And the "best" schedule looked nuts. Seven booths, then thirty, then fifteen. Try handing that to a supervisor.

## Whoever built the schedule already knew

The dumb rule, just open booths in step with passengers, did as well as my fancy search. And the airports were already pretty close to doing that.

So the schedule wasn't the problem. The wait comes from stuff a schedule can't see, like three big jets landing in the same twenty minutes.

## I'm still glad I ran it

It cost me an afternoon. The other way to find out is a six-month scheduling project and a very quiet final presentation.

Before you rebuild the shift plan, check how far off the current one really is. The people who made it might be better at this than you think.

---

*Every number here comes from real public data. Source: [US Customs and Border Protection, Airport Wait Times](https://awt.cbp.gov/). An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
