# Applied studies

Twenty-four short studies by Jonathan Ernster on operations, manufacturing, quality, space and work with AI agents. Each one asks a practical question, answers it with a small model, and comes in two versions: a paper in LaTeX and a blog post in plain English.

**Every shop, job and session here is made up.** The data comes from scripts with fixed seeds. The orbit study uses public physical constants. Nothing describes a real company, plant, product or person, so take the methods and use your own numbers.

## Run the shop

| Blog post | Paper | Files |
| --- | --- | --- |
| [A quarter of the jobs were late before we started](11-late-before-the-queue/blog.md) | [Late Before the Queue](11-late-before-the-queue/paper.pdf). How much lateness can a shop remove when some jobs arrive late? | [LaTeX](11-late-before-the-queue/paper.tex) · [model](11-late-before-the-queue/model.py) |
| [Be late on purpose (to one job)](12-fewest-late-jobs/blog.md) | [Fewest Late Jobs](12-fewest-late-jobs/paper.pdf). The Moore–Hodgson rule from one machine to a full shop, and its price | [LaTeX](12-fewest-late-jobs/paper.tex) · [model](12-fewest-late-jobs/model.py) |
| [78% of the time, nobody's touching it. So what?](20-why-work-waits/blog.md) | [Why Work Waits](20-why-work-waits/paper.pdf). A short card that finds the cause of idle time | [LaTeX](20-why-work-waits/paper.tex) · [model](20-why-work-waits/model.py) |
| [Write down when it got in line](21-wait-ledger/blog.md) | [A Ledger for Waiting](21-wait-ledger/paper.pdf). Two timestamps turn idle time into a list of queues | [LaTeX](21-wait-ledger/paper.tex) · [model](21-wait-ledger/model.py) |
| [Don't build a special lane for urgent jobs](19-split-or-share/blog.md) | [Split the Shop or Share It?](19-split-or-share/paper.pdf). Repeat work and urgent work on the same machines | [LaTeX](19-split-or-share/paper.tex) · [model](19-split-or-share/model.py) |
| [Same machines, three times the wait](09-cell-sizing/blog.md) | [Size the Cell from the Queue](09-cell-sizing/paper.pdf). Release rhythm and machine count decide the lead time of a small cell | [LaTeX](09-cell-sizing/paper.tex) · [model](09-cell-sizing/model.py) |
| [Where should the next operator go?](10-shift-crews/blog.md) | [Where to Put the Next Operator](10-shift-crews/paper.pdf). One crew budget, four shifts, and a service curve that saturates | [LaTeX](10-shift-crews/paper.tex) · [model](10-shift-crews/model.py) |

## Decide what to do first

| Blog post | Paper | Files |
| --- | --- | --- |
| [Your weekly board has too many numbers on it](01-decision-board/blog.md) | [A Weekly Board That Asks for Decisions](01-decision-board/paper.pdf). Alarm rules, late decisions, and metrics that cancel | [LaTeX](01-decision-board/paper.tex) · [model](01-decision-board/model.py) |
| [Oldest first is an expensive habit](03-cost-of-delay/blog.md) | [What a Day of Waiting Costs](03-cost-of-delay/paper.pdf). Rank blocked jobs by the cost of delay and compare that rank with age | [LaTeX](03-cost-of-delay/paper.tex) · [model](03-cost-of-delay/model.py) |
| [The option nobody prices is "do nothing"](04-do-nothing-line/blog.md) | [Put a Price on Do Nothing](04-do-nothing-line/paper.pdf). Idle machine hours, a new machine, and the option that every capital request leaves out | [LaTeX](04-do-nothing-line/paper.tex) · [model](04-do-nothing-line/model.py) |
| [Your riskiest job is the wrong one to rescue](13-predict-then-prescribe/blog.md) | [A Risk Score Is Not a Decision](13-predict-then-prescribe/paper.pdf). From late-job prediction to a list of jobs to expedite | [LaTeX](13-predict-then-prescribe/paper.tex) · [model](13-predict-then-prescribe/model.py) |
| ["Closed" doesn't mean "fixed"](14-action-closure/blog.md) | [Did the Action Work, and Did It Last?](14-action-closure/paper.pdf). Closing improvement actions on evidence | [LaTeX](14-action-closure/paper.tex) · [model](14-action-closure/model.py) |

## Quality and reviews

| Blog post | Paper | Files |
| --- | --- | --- |
| [If you've accepted it three times, change the drawing](16-repeat-dispositions/blog.md) | [The Third Time Should Be a Decision](16-repeat-dispositions/paper.pdf). Repeat acceptance of the same nonconformance on the same feature | [LaTeX](16-repeat-dispositions/paper.tex) · [model](16-repeat-dispositions/model.py) |
| [Ten good parts don't prove much](17-in-cell-quality/blog.md) | [When Can Quality Move into the Cell?](17-in-cell-quality/paper.pdf). Capability, small samples, and a safe rule for self-inspection | [LaTeX](17-in-cell-quality/paper.tex) · [model](17-in-cell-quality/model.py) |
| [Your backlog plan is a coin flip](08-review-queue-capacity/blog.md) | [Capacity for a Review Queue](08-review-queue-capacity/paper.pdf). A plan built on averages has an even chance to fail | [LaTeX](08-review-queue-capacity/paper.tex) · [model](08-review-queue-capacity/model.py) |

## Read the data honestly

| Blog post | Paper | Files |
| --- | --- | --- |
| [The most important downtime code is the blank one](02-missing-reason-codes/blog.md) | [Missing Reason Codes Are Data](02-missing-reason-codes/paper.pdf). Safe rules, honest tests, and a short card for the operator | [LaTeX](02-missing-reason-codes/paper.tex) · [model](02-missing-reason-codes/model.py) |
| [The day a quiet job becomes a problem](05-early-dwell-flag/blog.md) | [The Fourth Silent Day](05-early-dwell-flag/paper.pdf). Survival analysis finds jobs that will stand still for weeks | [LaTeX](05-early-dwell-flag/paper.tex) · [model](05-early-dwell-flag/model.py) |
| ["Planned" and "unplanned" might be telling you nothing](06-kinds-of-work/blog.md) | [How Many Kinds of Work?](06-kinds-of-work/paper.pdf). Cluster the jobs, test the clusters, and drop a label that explains nothing | [LaTeX](06-kinds-of-work/paper.tex) · [model](06-kinds-of-work/model.py) |

## Space

| Blog post | Paper | Files |
| --- | --- | --- |
| [Where can you park near the Moon?](22-stable-cislunar-orbits/blog.md) | [Which Earth–Moon Orbits Stay Put?](22-stable-cislunar-orbits/paper.pdf). Periodic orbits and their stability from public constants | [LaTeX](22-stable-cislunar-orbits/paper.tex) · [model](22-stable-cislunar-orbits/model.py) |
| [You can pull g-force off a launch webcast (if you clean it first)](07-webcast-telemetry/blog.md) | [Acceleration from a Webcast](07-webcast-telemetry/paper.pdf). How to recover a launch profile from the speed on the screen | [LaTeX](07-webcast-telemetry/paper.tex) · [model](07-webcast-telemetry/model.py) |

## AI agents and shared tools

| Blog post | Paper | Files |
| --- | --- | --- |
| [Stop pasting the rules into everything](18-point-to-the-rule/blog.md) | [Point to the Rule](18-point-to-the-rule/paper.pdf). Copied rules, stale instructions, and the review work that keeps them current | [LaTeX](18-point-to-the-rule/paper.tex) · [model](18-point-to-the-rule/model.py) |
| [Your computer already knows what you worked on](23-which-project/blog.md) | [Which Project Was That?](23-which-project/paper.pdf). Link a work session to its project from the files that it reads | [LaTeX](23-which-project/paper.tex) · [model](23-which-project/model.py) |
| [Will your tool outlive you?](15-handover/blog.md) | [What Survives the Handover](15-handover/paper.pdf). Which properties keep a management tool alive after its builder leaves | [LaTeX](15-handover/paper.tex) · [model](15-handover/model.py) |
| [Fifty installs and nobody's using it](24-how-ideas-travel/blog.md) | [Installs Do Not Show Reuse](24-how-ideas-travel/paper.pdf). How to measure if ideas travel between people | [LaTeX](24-how-ideas-travel/paper.tex) · [model](24-how-ideas-travel/model.py) |

## Run a study

Each folder has a `model.py` that makes the figure and every number in the paper. It needs Python 3.12, NumPy and Matplotlib.

```sh
cd studies/12-fewest-late-jobs
python model.py
```

The script writes `values.json`, `values.tex` and the figure. To build the paper, use [Tectonic](https://tectonic-typesetting.github.io/) in the same folder:

```sh
tectonic -Z search-path=../_shared paper.tex
```

The style file, the reference list and the shared code are in [`_shared`](_shared/).

## How these were made

An AI coding agent helped write the code, the text and the figures. The author is responsible for the content. These are working papers and have had no peer review. If you find a mistake, please open an issue.
