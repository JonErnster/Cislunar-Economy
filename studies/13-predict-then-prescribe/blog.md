# Your riskiest job is the wrong one to rescue

*Jonathan Ernster · December 25, 2026*

Say you've built a model that predicts which jobs will be late. It's good, too. You sort the list, red at the top, and tell the team to rescue from the top down.

![Left: share of late jobs by tenth of the work to slack ratio. Right: share of late jobs that six ways to choose would save with equal hours.](figure.png)

I simulated that. It saved 10% of the late jobs.

Then I picked jobs at random with the same hours. 10%.

## What went wrong

The model was fine. The question was wrong. The riskiest jobs tend to be huge and nearly out of time. You can pour the whole week into one of them and it'll *still* be late. Meanwhile three small ones that you could've saved in an afternoon slip by.

So I changed one thing. Take the risk, divide it by the hours it takes to rescue the job, and sort by that. Same model. Same hours. Now it saved 21%.

One division doubled the result.

## You might not need the model

The full model used six facts about each job. I also tried a single number: work left divided by time left. It was nearly as good at spotting trouble. In the calmest fifth of jobs, 3% ran late. In the tightest fifth, 82%.

You can do that one in a spreadsheet before lunch.

## Ask a better question

"Which jobs will be late?" is a fun question. "Which jobs will be on time *if we help*?" is the one you want. The only honest way to answer it is a small trial: flip a coin on which jobs get the push, then compare. About 55 jobs a side is enough if rushing cuts late jobs in half.

Even with a crystal ball, this shop could only save 41% with the hours it had. Some jobs are gone. Better to call that customer on Monday than to burn the week proving it.

---

*Every number here comes from made-up data and a script with a fixed seed. Nothing describes a real company, plant or person. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
