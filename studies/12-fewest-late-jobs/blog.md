# Be late on purpose (to one job)

*Jonathan Ernster · December 25, 2026*

Your queue's too long. You can't get everything out on time. You've got two choices: be a little late to almost everyone, or pick a few jobs and be properly late to those.

![Left: share of late jobs under four queue rules in a full shop. Right: mean days late of the late jobs under the same rules.](figure.png)

Most shops do the first one by accident. There's a rule from 1968 that does the second one on purpose, and it fits on an index card.

## The rule

1. Line the jobs up by due date.
2. Walk down the line, adding up the hours.
3. The moment something's going to be late, pull out the *longest* job so far and send it to the back.
4. Keep going.

That's it. For one machine it's provably the best you can do. I checked mine against every possible order on 200 small puzzles, and it went 200 for 200.

## In a full shop

One machine is easy mode. So I ran it in a pretend shop with six work centers. First come, first served left 54.9% of jobs late. This rule left 27.1%.

What about earliest due date, the one everyone recommends? 57.9%. It keeps feeding the machine jobs that are already lost, while the ones you could still save go late waiting behind them.

## Somebody pays

I don't want to oversell it. The jobs you send to the back stay back there. With first come, first served, a late job was 28 days late on average. With this rule, 57.

So I wouldn't let it run the floor by itself. I'd run it every morning and look at the jobs it gave up on. That's your phone call list. Those are the customers who need to hear from you today, or the jobs where a Saturday shift would really pay off.

And put a cap on it. Nothing sits forever.

Your time estimates don't need to be great, by the way. I scrambled mine by about a factor of two and the late jobs went from 27.1% to 28.9%.

---

*Every number here comes from made-up data and a script with a fixed seed. Nothing describes a real company, plant or person. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
