# Don't build a special lane for urgent jobs

*Jonathan Ernster · December 25, 2026*

Rush jobs mess up your nice steady work. Your steady work blocks your rush jobs. So somebody says it: let's set aside a couple of machines just for the rush stuff.

![Mean wait of repeat work on the left and urgent work on the right against utilization, for one queue, a split, and one queue with urgent first.](figure.png)

It feels obviously right. I tested it on six pretend machines.

- **Everybody shares one line:** rush jobs wait 0.7 days.
- **Two machines set aside for rush jobs:** rush jobs wait 8.5 days.

The special lane made rush jobs about twelve times slower.

## Why it backfires

Rush jobs are wild. Some take an hour, some take a week. With only two machines, one ugly job ties up half your lane while four machines sit across the aisle, off limits.

With six machines, one ugly job barely shows.

## One sentence beats a floor move

I kept the shared line and added a rule: *when a machine opens up, rush jobs go first.*

Rush jobs dropped to 0.1 days. Steady work went from 0.7 days to 1.0. Nobody moved a machine. Nobody even moved a chair.

## When I'd think twice

If your rush jobs are *long*, say three times a normal job, the rule starts to hurt. Steady work went up to 4.0 days in that case. Then I'd promise the steady work a minimum number of machines and let everything else float.

And keep the rush sticker scarce. If half the floor is a rush, none of it is.

A dedicated cell can still be a great idea, for a team that learns together and owns its work. Just don't build it to make rush jobs faster. For that, use the sentence.

---

*Every number here comes from made-up data and a script with a fixed seed. Nothing describes a real company, plant or person. An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
