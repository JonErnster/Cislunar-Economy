# Your computer already knows what you worked on

*Jonathan Ernster · December 25, 2026*

At the end of a week with an AI assistant, I've got a pile of sessions with names like "quick fix" and "continue from yesterday." Which project was that? No idea.

![Left: for four rules, the share of sessions with a right link, a wrong link and no link. Right: precision against coverage as the winner must lead by more votes.](figure.png)

I wanted a way to sort them without having to be disciplined about it. So I made up 20,000 sessions where I know the right answer and tried a few ideas.

## Folder names aren't enough

The obvious move is to go by the folder you started in, or the title. That gave an answer for only 41% of sessions, because people start in whatever folder happens to be open. Hi, it's me.

## Look at what it read

An assistant opens files. Files live in projects. So let every file it reads cast a vote, and the project with the most votes wins.

That got 75% of all sessions right. Twice as good as the folder.

## Let it say "I don't know"

Then the best tweak. The winner has to lead by at least two votes, or no answer. It answers less often, 42% of the time, but when it does, it's right 98% of the time.

I'll take a helper that says "not sure" over one that's confidently wrong.

## How to fool yourself

Say you check your work by looking at which project the session *saved* files to. Seems fair. But the assistant re-reads what it just saved, and now those reads are voting too. The answer leaked into the question. My score jumped to 91% and none of it was real.

Only count what happened *before* the first save.

One more thing I like about this: it never has to look at what you typed. Paths are enough. Your half-baked questions stay yours.

---

*Every number here comes from made-up data and a script with a fixed seed. Nothing describes a real company, plant or person. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
