# 78% of the time, nobody's touching it. So what?

*Jonathan Ernster · December 25, 2026*

You've seen this slide. "Our parts spend three quarters of their time just sitting there!" Gasps. Then somebody proposes a fix they read about.

![Left: four shops with different causes show the same idle share. Right: a table of true causes against the cause that the card names.](figure.png)

Here's my problem with it. I made four pretend shops, each with a completely different reason for the waiting. All four came out 78% idle.

Same number. Four different diseases.

## Four reasons work sits

1. **Other work's in the way.** Different kinds of jobs are fighting over the same machine.
2. **It got here too early.** Somebody released it long before anyone could start.
3. **It's waiting on someone else.** A vendor, a lab, another building.
4. **Plain old line.** It's queued up behind more of the same.

Each one has its own fix, and the fixes don't swap. Holding jobs at the door is great for number two. It does nothing for a part sitting at a vendor.

## A card with five lines

So I made a little scorecard you can fill in from finished jobs: how long before the first step, how much longer the jobs with an outside step take, that kind of thing. Whichever score is highest is your main suspect.

With 20 jobs it got the answer right 76% of the time. With 50 jobs, 88%.

It's my card on my fake shops, so of course it looks good. Yours will be messier.

## Is it worth the trouble?

Fix the right cause and lead time dropped 33%. Put the same effort into a cause picked at random and it dropped 12%.

So before you kick off the big program, pull fifty finished jobs and fill in the card. Then go stand next to five jobs that are sitting right now and ask somebody why. If they tell you something different, believe them.

---

*Every number here comes from made-up data and a script with a fixed seed. Nothing describes a real company, plant or person. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
