# The perfect scheduling rule beat a dumb one by a point

*Jonathan Ernster · December 26, 2026*

There's a scheduling rule from 1968 that's proven to give you the fewest late jobs on one machine. Proven! With math! I've been a little in love with it for years.

![Left: the share of late tasks for four rules at six work speeds; the lines are close. Right: mean days late is 43 for two rules and 21 for the other two.](figure.png)

So I finally tried it on real work.

## Real tasks, real due dates

The Apache Software Foundation keeps its to-do lists out in the open. I found 802 finished tasks with both a due date and logged hours. In real life, 64% of them finished late. (Hi. Same.)

I took the real queues and ran them through one worker, one hour of work a day, with four different rules for what to grab next:

- First come, first served: 32% late
- Earliest due date: 34% late
- Shortest one first: 30% late
- The famous proven rule: 30% late

The genius rule beat "do the short one first" by about one point.

## Well, that's humbling

The rule isn't broken. Real queues just don't give it much to work with. Most tasks took about an hour. New stuff kept showing up after the plan was made.

What did move the needle was time. Give the worker four hours a day and every rule lands around one in ten late.

There's a catch with both of the good rules, too. They win by letting the big ugly task wait. In one queue it ended up 300 days late.

## So here's my new rule

Knock out the short ones. Put the big one on the calendar with its own block, because no rule's ever going to pick it for you. And if most of your list is late, the order isn't your problem. You've promised too much.

---

*Every number here comes from real public data. Source: [Apache Software Foundation, public issue tracker](https://issues.apache.org/jira/). An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
