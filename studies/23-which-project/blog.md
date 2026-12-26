# Your files already know what you worked on

*Jonathan Ernster · December 26, 2026*

Friday, 4:45. The timesheet wants to know which project you worked on Tuesday. You have no idea. Nobody does.

![Left: a vote of the changed files names the correct project for 93 percent of later changes. Right: when the rule may stay silent, 99 percent of its answers are correct.](figure.png)

Your files do, though.

## A test with an answer key

I needed a place where people always write down the project, so I could check. Apache Hadoop, a giant open-source project, is perfect. It's really four projects living in one house, and most changes say which one it's for.

I let a simple rule learn from the first 15,000 changes. Then it guessed on the next 10,000 by letting the changed files vote. Mostly storage files? Call it storage.

It was right 95% of the time. No AI. Just counting folders and letting them vote.

## Let it shrug

Then I gave it permission to say "not sure." It only answers when the vote's lopsided.

It went quiet on about a third of them, and got 99% of the rest right.

I'd take that deal every time. Fill in the easy ones, and ask me about the weird ones. A tool that says "I don't know" is one I'll believe when it says "I do."

## I almost fooled myself

About 10,000 of the older changes also added a line to a file called CHANGES.txt inside their own project. If I'd left those in, my rule would've looked like a genius. All it'd be doing is reading the answer off the label.

So whenever something works a little too well, go look for the label.

And if you try this with your own team's files, ask them first. Nobody likes finding out their folders have been talking.

---

*Every number here comes from real public data. Source: [Apache Hadoop, public Git history](https://github.com/apache/hadoop), Apache Software Foundation. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
