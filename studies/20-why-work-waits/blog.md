# The job was waiting. So was the machine.

*Jonathan Ernster · December 26, 2026*

You've seen the slide. "Our parts spend most of their life waiting!" Everyone nods. Then somebody says, "Yep, we need another machine."

![Left: 52 percent of the waiting time passed while the next station was free. Right: lapping and quality check hold the most waiting time.](figure.png)

Do we, though?

I found a public log from a real machine shop. 225 real orders, every start and stop. And yep, those orders sat 89% of the time.

But I got to ask the next question. While the job was sitting there, what was the machine doing?

## Mostly nothing

- **Busy with another job:** 17% of the waiting time.
- **Free, with the shop running:** 52%.
- The rest was between runs on the same machine, or the shop was closed.

So for every hour a job waited on a busy machine, it waited three on one that was just... there.

The busiest machine in the place was behind less than one percent of the waiting!

## So what was missing?

The log doesn't say. That's kind of the point. Nobody was writing it down. I'd bet on a person, a tool, a program, the rest of the batch, or just nobody knowing that job was next.

What I do know is where to look. The longest tenth of the waits held 72% of the time. You don't have to fix every little gap. You've got to go find the job that's been sitting since last Tuesday.

## Do the math before you buy

Make every machine 30% faster in that shop and jobs get done about 3% sooner. Cut the "machine's free and nothing's happening" time by 30% and it's 14%.

Tomorrow, find one job that's waiting on a machine that isn't running. Ask why. Write it down. Do that twenty times and you'll know more than the slide does.

---

*Every number here comes from real public data. Source: [Production Analysis with Process Mining Technology, 4TU.ResearchData](https://doi.org/10.4121/uuid:68726926-5ac5-4fab-b873-ee76ea412399), Dafna Levy, 2014. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
