# Write down when it got in line

*Jonathan Ernster · December 26, 2026*

If you want to know what's really slow, you need two numbers per job. When it got in line, and when it was done. That's it. That's the system.

![Left: new tree requests hold 14 percent of all waiting days. Right: for most agencies the count of open requests agrees with Little's Law, and for three it is far off.](figure.png)

I tried it on the biggest line I could find: every request New Yorkers sent the city in 2024. All 3.46 million of them.

## The count points you the wrong way

What do people ask for the most? Parking and noise, mostly. The top five kinds are 44% of all requests.

They're about 1.3% of the waiting.

The waiting lives somewhere else. "Please plant a tree" alone is 14% of all the days anybody waited. Ten kinds of request, out of 143, hold 53%.

If you'd built your chart from counts, you'd have spent the year on parking.

## It can check itself

This is the part I love. There's an old rule: the number of things in line equals how many show up per day times how long each one waits. As long as things are fairly steady, it works anywhere. Coffee shop, machine shop, city hall.

So if you've got the two timestamps, you can work out how many should be open and then go count.

For 7 of the 12 agencies I checked, it matched within 15%. For Parks, the math said about 41,000 and the count said about 95,000.

So where'd the other 54,000 come from? Old stuff. A big pile from before 2024 that the new averages never see.

## Start small

Add one column: "got in line." Fill it in for a month. Then add up the days by type and look at the top three.

And count your pile once. If it's twice what the math says, there's something old at the bottom. There's always something old at the bottom.

---

*Every number here comes from real public data. Source: [NYC Open Data, 311 Service Requests](https://data.cityofnewyork.us/d/erm2-nwe9). An AI coding agent helped me with the code and the draft.*

[Read the paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Run the model](model.py) · [All studies](../README.md)
