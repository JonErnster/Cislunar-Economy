# Stop pasting the rules into everything

*Jonathan Ernster · December 25, 2026*

Quick question. How many places have you pasted the same rule?

![Left: share of files with a stale rule against months between reviews, for one, three and five copied rules. Right: changes that wait for one reviewer at three arrival rates.](figure.png)

I've got instruction files for AI agents, checklists, how-to pages. It's so easy to copy the important bit from the official document and drop it in. It's right there, it's handy, it's correct.

It's correct *today*.

## The math on stale

Say the official rule changes about once every fourteen months, and you review your files once a year. That feels responsible. A file with one copied rule is wrong 35% of the time. With three copied rules, 68%.

Read that again. You're reviewing on schedule and two out of three files have something wrong in them.

A person might squint at an old rule and go check. An agent won't. It'll do exactly what the page says, very politely.

## Just point

So don't copy it. Write the name of the rule and where it lives, and tell the reader to go look. That can break too, when a link dies. But a dead link is loud. A stale copy is quiet. I'll take loud.

Then add one line for the agents: *if you can't open the source, stop and tell me.* Without that, it'll guess, and you're back where you started.

## Mind the reviewer

"Fine, we'll just approve every change." I tried that too. One person, thirty minutes a day, ten minutes a change. At two changes a day, no sweat. At three and a half, they've got about 127 waiting by the end of the year.

You know what happens then. They start clicking approve.

So save the human for the changes with teeth, like giving an agent permission to write somewhere new. Let a script check the rest.

Open one of your files today and count the pasted rules. It's a short, humbling exercise.

---

*Every number here comes from made-up data and a script with a fixed seed. Nothing describes a real company, plant or person. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
