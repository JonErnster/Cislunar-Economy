# Applied studies

Twenty-four short studies by Jonathan Ernster on operations, manufacturing, quality, space and work with AI agents. Each one asks a practical question and answers it with real public data. It comes in two versions: a paper in LaTeX and a blog post in plain English.

**Every number comes from real records that anyone can download.** The studies use government open data, scientific data sets, regulations, orbit catalogs and public software histories. There is no synthetic data. Where a script makes a random draw, it splits, shuffles or resamples real records. The [source table](#sources) names the source of each study, and [`SOURCES.json`](_shared/SOURCES.json) records the address, the date and the SHA-256 value of each file.

## Run the shop

| Blog post | Paper | Files |
| --- | --- | --- |
| [A third of the late flights were late before they started](11-late-before-the-queue/blog.md) | [Late Before the Queue](11-late-before-the-queue/paper.pdf). How much airline lateness came in with the aircraft? 7 million US flights in 2024 | [LaTeX](11-late-before-the-queue/paper.tex) · [model](11-late-before-the-queue/model.py) · [figure data](11-late-before-the-queue/figure_data.csv) |
| [The perfect scheduling rule beat a dumb one by a point](12-fewest-late-jobs/blog.md) | [Fewest Late Jobs](12-fewest-late-jobs/paper.pdf). The Moore–Hodgson rule on 475 real tasks with real due dates | [LaTeX](12-fewest-late-jobs/paper.tex) · [model](12-fewest-late-jobs/model.py) · [figure data](12-fewest-late-jobs/figure_data.csv) |
| [The job was waiting. So was the machine.](20-why-work-waits/blog.md) | [Why Work Waits](20-why-work-waits/paper.pdf). 225 real shop orders, and what the next machine did while they waited | [LaTeX](20-why-work-waits/paper.tex) · [model](20-why-work-waits/model.py) · [figure data](20-why-work-waits/figure_data.csv) |
| [Write down when it got in line](21-wait-ledger/blog.md) | [A Ledger for Waiting](21-wait-ledger/paper.pdf). Two timestamps on 3.46 million New York City service requests | [LaTeX](21-wait-ledger/paper.tex) · [model](21-wait-ledger/model.py) · [figure data](21-wait-ledger/figure_data.csv) |
| [Don't build a special lane for urgent jobs](19-split-or-share/blog.md) | [Split the Shop or Share It?](19-split-or-share/paper.pdf). One ambulance pool with priorities, and two passport lines in one hall | [LaTeX](19-split-or-share/paper.tex) · [model](19-split-or-share/model.py) · [figure data](19-split-or-share/figure_data.csv) |
| [The queue math explained a tenth of the wait](09-cell-sizing/blog.md) | [Size the Cell from the Queue](09-cell-sizing/paper.pdf). A test of the queue formula on the stations of a real machine shop | [LaTeX](09-cell-sizing/paper.tex) · [model](09-cell-sizing/model.py) · [figure data](09-cell-sizing/figure_data.csv) |
| [I tried to fix the airport line with a better schedule](10-shift-crews/blog.md) | [Where to Put the Next Operator](10-shift-crews/paper.pdf). The same passport booth hours at other times of the day, at six US airport terminals | [LaTeX](10-shift-crews/paper.tex) · [model](10-shift-crews/model.py) · [figure data](10-shift-crews/figure_data.csv) |

## Decide what to do first

| Blog post | Paper | Files |
| --- | --- | --- |
| [Your weekly board has too many numbers on it](01-decision-board/blog.md) | [A Weekly Board That Asks for Decisions](01-decision-board/paper.pdf). False alarms on real weekly numbers: 15 US airlines in 2024 | [LaTeX](01-decision-board/paper.tex) · [model](01-decision-board/model.py) · [figure data](01-decision-board/figure_data.csv) |
| [Oldest first is an expensive habit](03-cost-of-delay/blog.md) | [What a Day of Waiting Costs](03-cost-of-delay/paper.pdf). Rank late projects by money or by age: 1,488 New York City capital projects | [LaTeX](03-cost-of-delay/paper.tex) · [model](03-cost-of-delay/model.py) · [figure data](03-cost-of-delay/figure_data.csv) |
| [The option nobody prices is "do nothing"](04-do-nothing-line/blog.md) | [Put a Price on Do Nothing](04-do-nothing-line/paper.pdf). How often did growth use up the spare capacity of US machine shops, 1972 to 2026? | [LaTeX](04-do-nothing-line/paper.tex) · [model](04-do-nothing-line/model.py) · [figure data](04-do-nothing-line/figure_data.csv) |
| [The person most at risk is the wrong one to help first](13-predict-then-prescribe/blog.md) | [A Risk Score Is Not a Decision](13-predict-then-prescribe/paper.pdf). Who should get the letter? A field experiment with 229,444 voters | [LaTeX](13-predict-then-prescribe/paper.tex) · [model](13-predict-then-prescribe/model.py) · [figure data](13-predict-then-prescribe/figure_data.csv) |
| ["It worked!" (Did it, though?)](14-action-closure/blog.md) | [Did the Action Work, and Did It Last?](14-action-closure/paper.pdf). Bus lane cameras and bus speed on 44 New York City routes | [LaTeX](14-action-closure/paper.tex) · [model](14-action-closure/model.py) · [figure data](14-action-closure/figure_data.csv) |

## Quality and reviews

| Blog post | Paper | Files |
| --- | --- | --- |
| [Found it twice? You'll probably find it again](16-repeat-dispositions/blog.md) | [The Third Time Should Be a Decision](16-repeat-dispositions/paper.pdf). Does the same finding come back? 46,768 restaurant inspections in New York City | [LaTeX](16-repeat-dispositions/paper.tex) · [model](16-repeat-dispositions/model.py) · [figure data](16-repeat-dispositions/figure_data.csv) |
| [Ten good parts don't prove much](17-in-cell-quality/blog.md) | [When Can Quality Move into the Cell?](17-in-cell-quality/paper.pdf). What the first ten measured units prove, on real process data | [LaTeX](17-in-cell-quality/paper.tex) · [model](17-in-cell-quality/model.py) · [figure data](17-in-cell-quality/figure_data.csv) |
| [Your backlog plan is a coin flip](08-review-queue-capacity/blog.md) | [Capacity for a Review Queue](08-review-queue-capacity/paper.pdf). How often does a plan built on averages fail? 24 years of FDA device reviews | [LaTeX](08-review-queue-capacity/paper.tex) · [model](08-review-queue-capacity/model.py) · [figure data](08-review-queue-capacity/figure_data.csv) |

## Read the data honestly

| Blog post | Paper | Files |
| --- | --- | --- |
| [Half the distracted drivers vanished in one month](02-missing-reason-codes/blog.md) | [Missing Reason Codes Are Data](02-missing-reason-codes/paper.pdf). One change in the records moved the most common cause of New York City crashes | [LaTeX](02-missing-reason-codes/paper.tex) · [model](02-missing-reason-codes/model.py) · [figure data](02-missing-reason-codes/figure_data.csv) |
| [There's no magic day when a quiet job goes bad](05-early-dwell-flag/blog.md) | [The Fourth Quiet Day](05-early-dwell-flag/paper.pdf). What the age of a request says about its future: 266,200 requests to the New York City parks department | [LaTeX](05-early-dwell-flag/paper.tex) · [model](05-early-dwell-flag/model.py) · [figure data](05-early-dwell-flag/figure_data.csv) |
| [The part name told us almost nothing](06-kinds-of-work/blog.md) | [How Many Kinds of Work?](06-kinds-of-work/paper.pdf). What explains the lead time of 225 real shop orders? | [LaTeX](06-kinds-of-work/paper.tex) · [model](06-kinds-of-work/model.py) · [figure data](06-kinds-of-work/figure_data.csv) |

## Space

| Blog post | Paper | Files |
| --- | --- | --- |
| [Where can you park near the Moon?](22-stable-cislunar-orbits/blog.md) | [Which Earth–Moon Orbits Stay Put?](22-stable-cislunar-orbits/paper.pdf). Stability in the JPL catalog of 52,228 periodic orbits, and two flights that used them | [LaTeX](22-stable-cislunar-orbits/paper.tex) · [model](22-stable-cislunar-orbits/model.py) · [figure data](22-stable-cislunar-orbits/figure_data.csv) |
| [You can pull acceleration off a launch webcast (if you clean it first)](07-webcast-telemetry/blog.md) | [Acceleration from a Webcast](07-webcast-telemetry/paper.pdf). How long must the smoothing window be? Speed readings from 44 public launches | [LaTeX](07-webcast-telemetry/paper.tex) · [model](07-webcast-telemetry/model.py) · [figure data](07-webcast-telemetry/figure_data.csv) |

## AI agents and shared tools

| Blog post | Paper | Files |
| --- | --- | --- |
| [Stop pasting the rules into everything](18-point-to-the-rule/blog.md) | [Point to the Rule](18-point-to-the-rule/paper.pdf). How fast does a copied rule go stale? 1,525 sections of US federal rules | [LaTeX](18-point-to-the-rule/paper.tex) · [model](18-point-to-the-rule/model.py) · [figure data](18-point-to-the-rule/figure_data.csv) |
| [Your files already know what you worked on](23-which-project/blog.md) | [Which Project Was That?](23-which-project/paper.pdf). Link a change to its project from the files it touched: 24,967 changes in Apache Hadoop | [LaTeX](23-which-project/paper.tex) · [model](23-which-project/model.py) · [figure data](23-which-project/figure_data.csv) |
| [Will your tool outlive you?](15-handover/blog.md) | [What Survives the Handover](15-handover/paper.pdf). Which tools were still alive after five years? 17,120 packages of the R library | [LaTeX](15-handover/paper.tex) · [model](15-handover/model.py) · [figure data](15-handover/figure_data.csv) |
| [364,812 installs, and nothing's built on it](24-how-ideas-travel/blog.md) | [Installs Do Not Show Reuse](24-how-ideas-travel/paper.pdf). 82 million installs of 8,296 Homebrew packages, and who asked for them | [LaTeX](24-how-ideas-travel/paper.tex) · [model](24-how-ideas-travel/model.py) · [figure data](24-how-ideas-travel/figure_data.csv) |

## Sources

The data belongs to its publishers and stays under their terms. This repository holds only the results and the scripts that download the files. Each paper names the license or the terms of its data.

| Study | Source |
| --- | --- |
| [01 A Weekly Board That Asks for Decisions](01-decision-board/blog.md) | [Bureau of Transportation Statistics, airline on-time data for 2024](https://www.transtats.bts.gov/) |
| [02 Missing Reason Codes Are Data](02-missing-reason-codes/blog.md) | [NYC Open Data, Motor Vehicle Collisions](https://data.cityofnewyork.us/d/h9gi-nx95), New York City Police Department |
| [03 What a Day of Waiting Costs](03-cost-of-delay/blog.md) | [NYC Open Data, Capital Projects Dashboard](https://data.cityofnewyork.us/d/fb86-vt7u), Mayor's Office of Operations |
| [04 Put a Price on Do Nothing](04-do-nothing-line/blog.md) | [Federal Reserve G.17](https://www.federalreserve.gov/releases/g17/) and [Census Bureau, Quarterly Survey of Plant Capacity Utilization](https://www.census.gov/programs-surveys/qpc.html) |
| [05 The Fourth Quiet Day](05-early-dwell-flag/blog.md) | [NYC Open Data, 311 Service Requests](https://data.cityofnewyork.us/d/erm2-nwe9), Department of Parks and Recreation |
| [06 How Many Kinds of Work?](06-kinds-of-work/blog.md) | [Production Analysis with Process Mining Technology, 4TU.ResearchData](https://doi.org/10.4121/uuid:68726926-5ac5-4fab-b873-ee76ea412399), Dafna Levy, 2014 |
| [07 Acceleration from a Webcast](07-webcast-telemetry/blog.md) | [Telemetry-Data](https://github.com/shahar603/Telemetry-Data), readings from public launch webcasts |
| [08 Capacity for a Review Queue](08-review-queue-capacity/blog.md) | [US Food and Drug Administration, 510(k) database](https://www.fda.gov/medical-devices/510k-clearances/downloadable-510k-files) |
| [09 Size the Cell from the Queue](09-cell-sizing/blog.md) | [Production Analysis with Process Mining Technology, 4TU.ResearchData](https://doi.org/10.4121/uuid:68726926-5ac5-4fab-b873-ee76ea412399), Dafna Levy, 2014 |
| [10 Where to Put the Next Operator](10-shift-crews/blog.md) | [US Customs and Border Protection, Airport Wait Times](https://awt.cbp.gov/) |
| [11 Late Before the Queue](11-late-before-the-queue/blog.md) | [Bureau of Transportation Statistics, airline on-time data for 2024](https://www.transtats.bts.gov/) |
| [12 Fewest Late Jobs](12-fewest-late-jobs/blog.md) | [Apache Software Foundation, public issue tracker](https://issues.apache.org/jira/) |
| [13 A Risk Score Is Not a Decision](13-predict-then-prescribe/blog.md) | [Gerber, Green and Larimer (2008)](https://doi.org/10.1017/S000305540808009X), data file from the [QSS repository](https://github.com/kosukeimai/qss) |
| [14 Did the Action Work, and Did It Last?](14-action-closure/blog.md) | [MTA Bus Speeds](https://data.ny.gov/d/cudb-vcni) and [MTA Bus Automated Camera Enforced Routes](https://data.ny.gov/d/ki2b-sg5y), Metropolitan Transportation Authority |
| [15 What Survives the Handover](15-handover/blog.md) | [crandb, the release history of CRAN](https://crandb.r-pkg.org/), METACRAN project |
| [16 The Third Time Should Be a Decision](16-repeat-dispositions/blog.md) | [NYC Open Data, Restaurant Inspection Results](https://data.cityofnewyork.us/d/43nn-pn8j), Department of Health and Mental Hygiene |
| [17 When Can Quality Move into the Cell?](17-in-cell-quality/blog.md) | [SECOM, UCI Machine Learning Repository](https://doi.org/10.24432/C54305), McCann and Johnston, and the [4TU production log](https://doi.org/10.4121/uuid:68726926-5ac5-4fab-b873-ee76ea412399), Dafna Levy |
| [18 Point to the Rule](18-point-to-the-rule/blog.md) | [Electronic Code of Federal Regulations](https://www.ecfr.gov/), Office of the Federal Register |
| [19 Split the Shop or Share It?](19-split-or-share/blog.md) | [NYC Open Data, EMS Incident Dispatch Data](https://data.cityofnewyork.us/d/76xm-jjuj), and [US Customs and Border Protection, Airport Wait Times](https://awt.cbp.gov/) |
| [20 Why Work Waits](20-why-work-waits/blog.md) | [Production Analysis with Process Mining Technology, 4TU.ResearchData](https://doi.org/10.4121/uuid:68726926-5ac5-4fab-b873-ee76ea412399), Dafna Levy, 2014 |
| [21 A Ledger for Waiting](21-wait-ledger/blog.md) | [NYC Open Data, 311 Service Requests](https://data.cityofnewyork.us/d/erm2-nwe9) |
| [22 Which Earth–Moon Orbits Stay Put?](22-stable-cislunar-orbits/blog.md) | NASA/JPL [Three-Body Periodic Orbits](https://ssd.jpl.nasa.gov/tools/periodic_orbits.html) and [Horizons](https://ssd.jpl.nasa.gov/horizons/) |
| [23 Which Project Was That?](23-which-project/blog.md) | [Apache Hadoop, public Git history](https://github.com/apache/hadoop), Apache Software Foundation |
| [24 Installs Do Not Show Reuse](24-how-ideas-travel/blog.md) | [Homebrew formulae and analytics](https://formulae.brew.sh/analytics/), 90 days to December 26, 2026 |

Three things to know about the data:

- The studies use counts and totals. They name no person and no business that was inspected.
- Some sources change each day, such as Homebrew, Jira and the New York City tables. A later download can give slightly different numbers.
- Most records come from public services. Only two data sets hold records from inside a factory. Each paper has a section on its limits.

## Run a study

You need Python 3.12 with NumPy and Matplotlib. Study 04 also uses openpyxl, and study 23 uses Git. First get the public data. The files go in `studies/_data`, and Git ignores this folder.

```sh
cd studies
python _shared/sources.py
python 12-fewest-late-jobs/model.py
```

The script writes `values.json`, `values.tex`, `figure_data.csv` and the figure. To build the paper, use [Tectonic](https://tectonic-typesetting.github.io/) in the folder of the study:

```sh
cd 12-fewest-late-jobs
tectonic -Z search-path=../_shared paper.tex
```

The style file, the reference list and the shared code are in [`_shared`](_shared/).

## How these were made

An AI coding agent helped write the code, the text and the figures. The author is responsible for the content. These are working papers and have had no peer review. If you find a mistake, please open an issue.
