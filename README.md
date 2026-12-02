# Are Polymarket prices calibrated probabilities?

A reliability study of resolved Polymarket markets. The headline sample is **nine complete,
tiled harvests of resolutions, 6 September to 25 November 2026: 106,019 markets and 240,548 quote–outcome
pairs**, at one hour, one day, seven days and thirty days before resolution.

![reliability diagram](reliability.png)

## The question

A prediction-market price is only a probability if it behaves like one: of everything
the market prices at 70 per cent, roughly 70 per cent should happen. That is a
*reliability* question, and it is the same question I ask of any model's stated uncertainty:
does a claimed 90 per cent interval really cover 90 per cent? This repository points the same discipline at market prices.

## Headline result

**Away from even odds, Polymarket prices are too extreme.** Markets quoted at 5 to 35
per cent resolve Yes more often than quoted, and markets quoted at 65 to 95 per cent
less often, at both one day and one hour before resolution; at one hour the two extreme bands (0 to 5 and,
from the fifth week, 95 to 100 per cent) join them, by fractions of a point, and from the sixth
harvest the 95 to 100 per cent band does so at one day as well. The 35 to 65 per cent band,
which holds most of the book, sits close to its quotes but, from the ninth harvest, not on them: it reads overpriced
by under a point at one hour and one day (0.7 and 0.6 points, both clear of zero by event) and by 1.3 points at seven
days; only at thirty days does it still span zero by event. From the fourth week the same shape is visible at seven days on both sides, and at
thirty days on both sides, though more weakly there; the fifth to ninth harvests left all of that in place,
and from the eighth the seven-day 85 to 95 per cent band joins it (overpriced by 3.7 points at the ninth, clear of zero by event).
The one exception, from the seventh harvest, is the thirty-day 85 to 95 per cent band, which became testable and
reads *underpriced*, against the shape; it rests largely on a single election night and is not yet evidence of
anything (see below).

This replaces two earlier headlines, both withdrawn below. It now rests on nine complete,
consecutive harvests, and the shape held across the second to ninth without being
softened away; two weeks was the minimum this study had set itself before calling the
pattern persistent. It still comes with a caution that may yet kill it: noisy quotes produce
exactly this shape on their own (see *What could explain it*).

| Quote taken | n | Brier | reliability ↓ | resolution ↑ | uncertainty | beats base rate by |
|---|---:|---:|---:|---:|---:|---:|
| 30 days before | 4,597 | 0.1542 | 0.0018 | 0.0831 | 0.2374 | 0.0831 |
| 7 days before | 49,826 | 0.2054 | 0.0007 | 0.0367 | 0.2449 | 0.0396 |
| 1 day before | 92,948 | 0.2177 | 0.0016 | 0.0298 | 0.2471 | 0.0294 |
| 1 hour before | 93,177 | 0.1927 | 0.0020 | 0.0554 | 0.2470 | 0.0543 |

**Do not read the Brier column across rows.** Different markets survive at different
horizons (only 4,597 have a quote a full 30 days out, because the price-history window
itself is about 30 days), so the rows are different samples. Compare reliability within
a horizon, not Brier across horizons.

## Is it tradable? Not established: it depends on a spread I have not measured

**Corrected 2 December 2026.** Until then this section said the strategy loses money. That was a bug in
`backtest.py`, described in the correction below.

A reliability finding is a statement about frequencies. It is not a statement about money, and
`analyse.py` says so itself in limitation 4: the quotes above are mids, not executable prices.
`backtest.py` asks what the pattern would have earned at an assumed cost.

The test estimates each band's bias on markets that resolved earlier and trades the ones resolving
later, refitting as it walks forward. It buys Yes in bands that resolve Yes more often than quoted and
No in bands that resolve Yes less often. It charges a half-spread on entry because the quote is a mid,
keeps **one position per mutually exclusive event** (the legs of a "who will win X" market are one bet,
not many), and resamples whole events for the confidence interval.

At the best-powered horizon, seven days, on all nine harvests, across **6,833 independent events**:

| Assumed half-spread | PnL per contract | 95% event-clustered bootstrap |
|---:|---:|---|
| 0.01 | +0.0307 | +0.0193 to +0.0411 |
| 0.02 | +0.0207 | +0.0093 to +0.0311 |
| 0.03 | +0.0107 | −0.0007 to +0.0211 |
| 0.04 | +0.0007 | −0.0107 to +0.0111 |

Both halves of the headline pattern contribute. At a half-spread of 0.01, buying Yes in the 15 to 35 band
makes +0.031 per contract, and buying No makes +0.054 in the 65 to 85 band and +0.062 in the 85 to 95 band.
Always-Yes and always-No each lose about 0.01 on the same bets.

**This is not evidence of a tradable edge**, for five reasons:

1. **The spread is assumed, not measured.** The result disappears at a half-spread of about four cents, and
   I have no order-book data for these markets. That one number decides the question.
2. **The quote may not be a price anyone could trade at.** Noisy or stale mids produce the same pattern, and
   then the profit exists only against the recorded quote.
3. **The training window is too generous.** It ends when the traded market resolves, not when it was quoted, so
   a seven-day trade can use up to seven days of resolutions that were not yet known. Leaving a seven-day gap
   lowers the result, so the figures above are optimistic. Building that gap in is the next change.
4. **One leg per event is chosen by final volume**, which is only known afterwards.
5. **It is under three months of data from one venue**, with no model of depth.

Reproduce with the commands below. They read the current `observations_complete.csv`.

```
python3 backtest.py --horizon 168 --one-per-event
python3 backtest.py --horizon 168 --one-per-event --half-spread 0.04
python3 -m pytest                                       # checks the payoff by hand
```

`results_backtest.txt` holds the output at 25 November for half-spreads of 0.01 to 0.04, the thinner
thirty-day horizon, and the first six harvests.

Resolution is much lower than in the earlier, truncated sample. That is composition,
not a worse market: the complete weeks are dominated by short-dated Bitcoin up/down,
football and esports markets quoted near 50 per cent, which carry little information a
day out by construction.

## What the ninth harvest bought, 25 November 2026

The ninth harvest ran nine days after the eighth with a 30-day window (26 October to 25 November),
so it overlapped the previous runs by about three weeks; 27,351 markets appeared in both and were
deduplicated on market and horizon. It added 13,094 markets and 29,386 quote–outcome pairs. About
12,470 of the new markets closed 15 to 25 November; the other roughly 620 closed earlier but were not
in the previous run. The harvest found 41,430 eligible markets in 30 days, about 1,380 a day against
1,430 the run before, so it was not truncated; 160 were dropped for not settling to a clean binary,
825 for lack of served history, none to a network failure.

```
RELIABILITY -- quote taken 1 day before resolution   (n = 92948)
     quoted band     n  mean quote  realised           95% CI   verdict
           0%-5%  6309       1.5%      3.4% [ 3.0%,  3.9%]   market UNDERPRICED this band
          5%-15%  5407       9.7%     17.0% [16.0%, 18.0%]   market UNDERPRICED this band
         15%-35% 12976      25.3%     33.0% [32.2%, 33.8%]   market UNDERPRICED this band
         35%-65% 58757      49.8%     49.2% [48.8%, 49.6%]   market OVERPRICED this band
         65%-85%  6108      73.6%     66.5% [65.3%, 67.6%]   market OVERPRICED this band
         85%-95%  1709      90.2%     81.5% [79.6%, 83.3%]   market OVERPRICED this band
        95%-100%  1682      97.9%     96.9% [96.0%, 97.6%]   market OVERPRICED this band
```

Cluster bootstrap by Polymarket event, as before (gap is quote minus outcome, in points):

| Horizon, band | n | events | gap | 95% cluster CI | survives? |
|---|---:|---:|---:|---|---|
| 30 days, 15–35% | 566 | 393 | −6.8 | [−10.8, −2.9] | yes |
| 30 days, 35–65% | 1,956 | 766 | +2.6 | [−0.5, +5.6] | **no** |
| 30 days, 65–85% | 243 | 219 | +12.1 | [+5.8, +18.5] | yes |
| 30 days, 85–95% | 164 | 162 | −5.1 | [−7.7, −1.5] | yes, but midterm-driven |
| 7 days, 35–65% | 26,599 | 13,893 | +1.3 | [+0.5, +2.1] | yes |
| 7 days, 85–95% | 1,394 | 1,281 | +3.7 | [+1.8, +5.6] | yes |
| 7 days, 95–100% | 857 | 774 | +0.2 | [−1.0, +1.5] | **no** |
| 1 day, 35–65% | 58,757 | 45,056 | +0.6 | [+0.1, +1.0] | yes |
| 1 day, 95–100% | 1,682 | 1,257 | +1.0 | [+0.2, +1.8] | yes |
| 1 hour, 35–65% | 52,054 | 41,181 | +0.7 | [+0.2, +1.2] | yes |
| 1 hour, 95–100% | 6,548 | 4,478 | +0.4 | [+0.2, +0.7] | yes |

**No band became testable.** The only band still withheld, thirty days at 95 to 100 per cent,
has 347 quotes and still only 2 of the rarer outcome. The thirty-day 85 to 95 per cent band
received no new quotes and remains a midterm artefact: without 4 November it is n = 63 with 3 of
the rarer outcome.

**The even-odds band is no longer consistent at one hour and one day.** Both read overpriced
on Wilson and now clear zero by event, by 0.7 and 0.6 points on more than 50,000 quotes each.
Last week both spanned zero by event (one hour +0.5, [−0.0, +1.0]; one day +0.3, [−0.2, +0.8]).
It is not a midterm effect: without 4 November the one-day gap is +0.6, [+0.2, +1.1]. A gap of
well under a point is far inside any realistic spread, so it changes the description of the book,
not the tradability verdict, and it is the smallest effect in the study.

**The seven-day 85 to 95 per cent flip held.** Last week's change from consistent to overpriced,
which rested on one week's additions, survived the check: the gap widened from 2.7 to 3.7 points
and stays clear of zero by event.

**The seven-day 95 to 100 per cent band is back to consistent** (97.3 quoted, 97.1 realised,
n = 857), as expected once the safe-seat midterm quotes were diluted. Without 4 November it now
reads *overpriced* by 2.2 points ([+0.3, +4.3], n = 525), the same direction as the overshoot at
one day and one hour; that is a lead for the next harvests, not a finding.

**Everything else held.** No other verdict changed at any horizon.

## What the eighth harvest bought, 16 November 2026

The eighth harvest ran a week after the seventh with a 30-day window (17 October to 16 November),
so it overlapped the previous runs by about 23 days; 34,920 markets appeared in both and were
deduplicated on market and horizon. It added 6,752 markets and 14,768 quote–outcome pairs. About
6,200 of the new markets closed 9 to 16 November; the other roughly 540 closed earlier but were not
in the previous run. The harvest found 42,814 eligible markets in 30 days, about 1,430 a day against
1,480 the run before, so it was not truncated; 161 were dropped for not settling to a clean binary,
981 for lack of served history (the oldest days of the window ageing out), none to a network failure.
The week after the midterms was quiet: 860 to 1,260 new closures a day against 1,100 to 2,200 the week before.

```
RELIABILITY -- quote taken 7 days before resolution   (n = 43795)
     quoted band     n  mean quote  realised           95% CI   verdict
           0%-5%  2320       1.9%      1.8% [ 1.3%,  2.4%]   consistent with the quote
          5%-15%  3067       9.6%     12.4% [11.3%, 13.6%]   market UNDERPRICED this band
         15%-35%  8789      25.4%     28.6% [27.7%, 29.6%]   market UNDERPRICED this band
         35%-65% 23556      49.1%     47.9% [47.3%, 48.5%]   market OVERPRICED this band
         65%-85%  4044      73.5%     68.5% [67.0%, 69.9%]   market OVERPRICED this band
         85%-95%  1255      90.0%     87.3% [85.3%, 89.0%]   market OVERPRICED this band
        95%-100%   764      97.3%     98.6% [97.4%, 99.2%]   market UNDERPRICED this band
```

Cluster bootstrap by Polymarket event, as before (gap is quote minus outcome, in points):

| Horizon, band | n | events | gap | 95% cluster CI | survives? |
|---|---:|---:|---:|---|---|
| 30 days, 15–35% | 546 | 381 | −7.1 | [−11.2, −3.0] | yes |
| 30 days, 35–65% | 1,824 | 693 | +3.0 | [−0.3, +6.2] | **no** |
| 30 days, 65–85% | 232 | 209 | +13.2 | [+6.6, +20.1] | yes |
| 30 days, 85–95% | 164 | 162 | −5.1 | [−8.0, −1.5] | yes, but midterm-driven |
| 7 days, 35–65% | 23,556 | 12,316 | +1.2 | [+0.4, +2.1] | yes |
| 7 days, 85–95% | 1,255 | 1,157 | +2.7 | [+0.9, +4.8] | yes |
| 7 days, 95–100% | 764 | 700 | −1.3 | [−2.0, −0.4] | yes, but midterm-driven |
| 1 day, 95–100% | 1,543 | 1,142 | +1.1 | [+0.2, +2.0] | yes |
| 1 hour, 35–65% | 45,335 | 36,103 | +0.5 | [−0.0, +1.0] | **no** |
| 1 hour, 95–100% | 6,002 | 4,075 | +0.4 | [+0.2, +0.7] | yes |

**No band became testable.** The only band still withheld, thirty days at 95 to 100 per cent,
has 346 quotes and still only 2 of the rarer outcome. The thirty-day 85 to 95 per cent band
remains a midterm artefact: without 4 November it is n = 63 with 3 of the rarer outcome.

**The seven-day 85 to 95 per cent band flipped from consistent to overpriced** (90.0 quoted,
87.3 realised, n = 1,255), and it survives clustering by event. It is not a midterm effect:
without 4 November it reads 89.9 against 86.5. The new week drove it: 75 new quotes in the band
resolved Yes only 69 per cent of the time, spread over 65 events (crypto price thresholds,
football totals, basketball), so it is not one event. With it, the seven-day horizon now shows
the overshoot in every band from 5 to 95 per cent. The flip rests on one week's additions,
so the next harvest is the check on it.

**The one-hour 35 to 65 per cent band is not reported.** It reads half a point overpriced on
Wilson but spans zero by event, as the seven-day band did before it settled.

**Everything else held.** The 4 November caveats from the seventh harvest are unchanged.

## What the seventh harvest bought, 9 November 2026

The seventh harvest ran three weeks after the sixth (the weekly runs of 26 October and
2 November did not happen), so it took a 22-day window (18 October to 9 November) that
overlapped the previous one by about a day; 867 markets appeared in both and were
deduplicated on market and horizon. Nothing was lost to the gap: every market in it closed
inside the roughly 30-day window the price-history endpoint still serves. It added 31,308
markets and 73,533 quote–outcome pairs. The harvest found 32,555 eligible markets in 22 days,
about 1,480 a day against 1,370 a day the run before, so it was not truncated; 117 were
dropped for not settling to a clean binary, 263 for lack of served history, none to a network
failure.

**This window contains the US midterms (4 November).** Every House, Senate and governor race
is its own Polymarket event, so the event-cluster bootstrap treats them as independent, but
they share one national shock. Any band that moved because of 4 November is reported with
and without that day.

```
RELIABILITY -- quote taken 30 days before resolution   (n = 4252)
     quoted band     n  mean quote  realised           95% CI   verdict
           0%-5%   936       1.6%      0.9% [ 0.4%,  1.7%]   consistent with the quote
          5%-15%   356       9.1%      6.5% [ 4.3%,  9.5%]   consistent with the quote
         15%-35%   531      25.3%     32.6% [28.7%, 36.7%]   market UNDERPRICED this band
         35%-65%  1693      49.1%     46.2% [43.9%, 48.6%]   market OVERPRICED this band
         65%-85%   229      74.3%     61.1% [54.7%, 67.2%]   market OVERPRICED this band
         85%-95%   162      90.7%     95.7% [91.4%, 97.9%]   market UNDERPRICED this band
        95%-100%   345      96.7%     99.4% [97.9%, 99.8%]   n ok but only 2 of the rarer outcome -- no verdict
```

Cluster bootstrap by Polymarket event (gap is quote minus outcome, in points):

| Horizon, band | n | events | gap | 95% cluster CI | survives? |
|---|---:|---:|---:|---|---|
| 30 days, 15–35% | 531 | 371 | −7.2 | [−11.4, −3.0] | yes |
| 30 days, 35–65% | 1,693 | 626 | +2.9 | [−0.5, +6.2] | **no** |
| 30 days, 65–85% | 229 | 206 | +13.2 | [+6.5, +20.0] | yes |
| 30 days, 85–95% | 162 | 160 | −5.0 | [−7.8, −1.7] | yes, but see below |
| 7 days, 35–65% | 22,116 | 11,600 | +1.3 | [+0.5, +2.1] | yes |
| 7 days, 95–100% | 734 | 678 | −1.5 | [−2.2, −0.6] | yes, but see below |
| 1 day, 95–100% | 1,487 | 1,096 | +1.1 | [+0.2, +2.0] | yes |
| 1 hour, 95–100% | 5,620 | 3,831 | +0.4 | [+0.2, +0.7] | yes |

**The last untestable band between 5 and 95 per cent became testable.** The thirty-day
85 to 95 per cent band, withheld on the second sample-size rule since the first complete
week, now has 7 of the rarer outcome (n = 162). It reads *underpriced*: 90.7 quoted against
95.7 realised, the opposite of the overshoot everywhere else outside the middle band. But
101 of the 162 quotes are midterm races resolving on 4 November. Without that day the band
is 89.9 quoted against 95.1 realised on n = 61, the same direction, but with only 3 of the
rarer outcome, so it falls back under the rule. Every band from 5 to 95 per cent has now
cleared both rules at every horizon. This one cleared them on a single correlated night, so
it counts as a lead, not a finding: a heavy favourite a month out that resolves more often
than quoted.

**The seven-day favourite tail flipped, and the midterms account for all of it.** The 95 to
100 per cent band at seven days went from consistent to underpriced (97.3 quoted, 98.8
realised, n = 734). 327 of those quotes are safe midterm seats, every one of which resolved
Yes. Without 4 November the band reads 97.7 against 97.8, consistent as before. It is not
reported as a change.

**The seven-day 35 to 65 per cent band now survives clustering.** Last harvest it read one
point overpriced on Wilson but spanned zero by event, so it was held back. On 22,116 quotes
over 11,600 events its interval now clears zero, at +1.3 points. The gap is small, and it is the
kind the non-independence caveat below warns about, so it is noted rather than promoted to the
headline.

**Everything else held.** At one day and one hour every band outside 35 to 65 per cent still
overshoots toward its extreme, all clear of zero by event. The thirty-day 95 to 100 per cent
band has 345 quotes but still only 2 of the rarer outcome.

## What the sixth harvest bought, 19 October 2026

The sixth harvest ran nine days after the fifth, so it took a ten-day window (9 to 19 October)
that overlapped the previous one by about 29 hours; 1,526 markets appeared in both and were
deduplicated on market and horizon. It added 12,086 markets and 27,953 quote–outcome pairs.
The harvest found 13,685 eligible markets in ten days, about 1,370 a day against 1,220 a day
the week before, so it was not truncated; 59 were dropped for not settling to a clean binary,
14 for lack of served history, none to a network failure.

```
RELIABILITY -- quote taken 7 days before resolution   (n = 25191)
     quoted band     n  mean quote  realised           95% CI   verdict
           0%-5%  1202       1.7%      2.2% [ 1.5%,  3.2%]   consistent with the quote
          5%-15%  1765       9.5%     13.2% [11.7%, 14.9%]   market UNDERPRICED this band
         15%-35%  4933      25.5%     30.1% [28.9%, 31.4%]   market UNDERPRICED this band
         35%-65% 13947      49.3%     48.3% [47.5%, 49.2%]   market OVERPRICED this band
         65%-85%  2370      73.4%     69.5% [67.6%, 71.3%]   market OVERPRICED this band
         85%-95%   714      89.9%     88.7% [86.1%, 90.8%]   consistent with the quote
        95%-100%   260      97.8%     98.1% [95.6%, 99.2%]   consistent with the quote
```

Cluster bootstrap by Polymarket event, as before (gap is quote minus outcome, in points):

| Horizon, band | n | events | gap | 95% cluster CI | survives? |
|---|---:|---:|---:|---|---|
| 30 days, 15–35% | 428 | 274 | −6.1 | [−11.0, −1.2] | yes |
| 30 days, 35–65% | 1,482 | 510 | +3.6 | [−0.2, +7.4] | **no** |
| 30 days, 65–85% | 152 | 129 | +15.3 | [+6.9, +24.0] | yes |
| 7 days, 35–65% | 13,947 | 7,388 | +0.9 | [−0.1, +2.0] | **no** |
| 7 days, 65–85% | 2,370 | 2,002 | +4.0 | [+1.9, +6.1] | yes |
| 7 days, 95–100% | 260 | 229 | −0.3 | [−1.8, +1.6] | n/a, consistent |
| 1 day, 95–100% | 727 | 453 | +1.2 | [+0.1, +2.6] | yes |
| 1 hour, 95–100% | 3,689 | 2,348 | +0.4 | [+0.2, +0.8] | yes |

**One band became testable for the first time.** The 95 to 100 per cent band at seven days,
withheld since the first complete week on the second sample-size rule, now has five of the
rarer outcome (n = 260) and reads consistent with the quote, 97.8 quoted against 98.1 realised.

**The one-day favourite tail joined the one-hour one.** The 95 to 100 per cent band at one
day flipped from consistent to overpriced (98.0 quoted, 96.8 realised, n = 727), and it
survives the cluster bootstrap, though its interval only just clears zero. With it, at one
day as at one hour, every band outside 35 to 65 per cent now overshoots toward its extreme.

**The seven-day 35 to 65 per cent band is not reported.** It flipped to overpriced on Wilson,
by a one-point gap on almost 14,000 quotes, but grouped by event its interval spans zero, so it
gets the same treatment as the thirty-day band beside it. A one-point gap clearing a Wilson
interval at this n is what the non-independence caveat below predicts.

**The thirty-day bands held.** Longshots at 15 to 35 per cent remain about six points
underpriced and favourites at 65 to 85 per cent about fifteen points overpriced, both clear of
zero by event; the thirty-day 85 to 95 and 95 to 100 per cent bands still have only 3 and 2
of the rarer outcome.

## What the fifth week bought, 10 October 2026

The fifth complete week (4 to 10 October, a seven-day harvest whose window opened about
six hours before the previous harvest ran; the overlap is deduplicated on market and horizon)
added 8,190 markets and 18,791 quote–outcome pairs. The harvest found 8,546 eligible markets
in seven days, about 1,220 a day against 1,300 a day the week before, so it was not truncated.
It was a quiet week: no band became testable for the first time, and every verdict at thirty
days, seven days and one day is unchanged.

```
RELIABILITY -- quote taken 30 days before resolution   (n = 2542)
     quoted band     n  mean quote  realised           95% CI   verdict
           0%-5%   479       1.2%      1.7% [ 0.8%,  3.3%]   consistent with the quote
          5%-15%   226       9.2%      7.5% [ 4.7%, 11.7%]   consistent with the quote
         15%-35%   387      25.2%     31.5% [27.1%, 36.3%]   market UNDERPRICED this band
         35%-65%  1220      49.0%     45.2% [42.4%, 48.0%]   market OVERPRICED this band
         65%-85%   141      74.0%     58.2% [49.9%, 66.0%]   market OVERPRICED this band
         85%-95%    52      89.6%     94.2% [84.4%, 98.0%]   n ok but only 3 of the rarer outcome -- no verdict
        95%-100%    37      97.1%     94.6% [82.3%, 98.5%]   n ok but only 2 of the rarer outcome -- no verdict
```

Cluster bootstrap by Polymarket event, as last week (gap is quote minus outcome, in points):

| Horizon, band | n | events | gap | 95% cluster CI | survives? |
|---|---:|---:|---:|---|---|
| 30 days, 15–35% | 387 | 246 | −6.3 | [−11.4, −1.4] | yes |
| 30 days, 35–65% | 1,220 | 414 | +3.8 | [−0.3, +7.8] | **no** |
| 30 days, 65–85% | 141 | 119 | +15.8 | [+6.8, +25.0] | yes |
| 7 days, 65–85% | 1,712 | 1,475 | +2.7 | [+0.3, +5.1] | yes |
| 1 hour, 95–100% | 3,001 | 1,896 | +0.4 | [+0.1, +0.7] | yes |

**The thirty-day longshot band firmed up.** Last week the 15 to 35 per cent band only just
excluded zero under the cluster bootstrap; with 80 more quotes in the band its interval now sits clear
of it, at the same gap of about six points.

**The thirty-day favourite band held its size.** The 65 to 85 per cent gap is 15.8 points
again, now at n = 141, and its clustered interval narrowed. The first estimate (26.6 points
at n = 39) was too large; the second has now been repeated.

**The thirty-day 35 to 65 per cent band is still not reported.** It still reads overpriced on
Wilson and still spans zero when grouped by event, though only just.

**One verdict changed, at one hour.** The 95 to 100 per cent band flipped from consistent to
*overpriced* (99.5 quoted, 99.1 realised, n = 3,001), and it survives the cluster bootstrap.
It is a gap of 0.4 points, and it means that at one hour both tails are now too extreme, the
same shape the rest of the table shows. The 85 to 95 and 95 to 100 per cent bands at thirty
days now clear n = 30 but still have only 3 and 2 No outcomes, so they remain untestable.

## What the fourth week bought, 4 October 2026

The fourth complete week (27 September to 4 October, an eight-day harvest tiled against the
third with a one-day overlap deduplicated on market and horizon) added 9,008 markets and
20,494 quote–outcome pairs. The harvest found 10,423 eligible markets in eight days, in line
with the previous week's 10,078, so it was not truncated. The thirty-day horizon roughly
doubled, from n = 909 to n = 1,850, and that is where nearly everything moved:

```
RELIABILITY -- quote taken 30 days before resolution   (n = 1850)
     quoted band     n  mean quote  realised           95% CI   verdict
           0%-5%   370       1.4%      2.2% [ 1.1%,  4.2%]   consistent with the quote
          5%-15%   197       9.2%      8.6% [ 5.5%, 13.4%]   consistent with the quote
         15%-35%   307      24.8%     30.9% [26.0%, 36.3%]   market UNDERPRICED this band
         35%-65%   813      48.9%     45.1% [41.8%, 48.6%]   market OVERPRICED this band
         65%-85%   104      73.5%     57.7% [48.1%, 66.7%]   market OVERPRICED this band
         85%-95%    37      89.5%     91.9% [78.7%, 97.2%]   n ok but only 3 of the rarer outcome -- no verdict
        95%-100%    22      97.0%     95.5% [78.2%, 99.2%]   too few to judge (n<30)
```

The Wilson verdicts assume independent markets. This week every band that moved was also
re-checked with a cluster bootstrap that groups markets by their Polymarket event (one
event, one draw) and resamples events. The gap is quote minus outcome, in points:

| Horizon, band | n | events | gap | 95% cluster CI | survives? |
|---|---:|---:|---:|---|---|
| 30 days, 15–35% | 307 | 187 | −6.2 | [−12.1, −0.3] | yes, barely |
| 30 days, 35–65% | 813 | 292 | +3.8 | [−1.2, +8.4] | **no** |
| 30 days, 65–85% | 104 | 83 | +15.8 | [+4.8, +26.4] | yes |
| 7 days, 65–85% | 1,303 | 1,137 | +2.7 | [+0.1, +5.4] | yes, barely |

**The longshot side has now appeared at thirty days.** The 15 to 35 per cent band flipped
from consistent to *underpriced* (24.8 per cent quoted, 30.9 realised). On 27 September this
README said that at a month out the overshoot was visible on the favourite side only. That
is no longer true, though the clustered interval only just excludes zero.

**The favourite-side band flagged on 20 September held, and shrank.** The thirty-day 65 to 85
per cent band is still overpriced at n = 104, but the gap fell from 26.6 points (n = 39) to
15.8. That is what a real effect first measured on a small sample usually looks like: the
direction survived, and the first estimate was too large.

**The 35 to 65 per cent band at thirty days is flagged overpriced, and I do not report it.**
The Wilson interval just clears the mean quote, but grouped by event the interval spans zero,
and the thirty-day sample has a base rate of 32.5 per cent Yes, so a few large multi-market
events resolving No can move it. It is the band that holds most of the book, and a claim
that the market misprices it needs more than this.

**The shape now reaches seven days on both sides.** The seven-day 65 to 85 per cent band
flipped from consistent to *overpriced* (73.4 quoted, 70.7 realised, n = 1,303), joining
the 5 to 15 and 15 to 35 bands, which were already underpriced there. The effect is a few
points, as it is at one day.

**Two bands moved the other way or became testable.** At one day the 95 to 100 per cent band
went from overpriced back to *consistent* (98.1 quoted, 97.0 realised, n = 466). At thirty
days the 0 to 5 per cent band cleared the rarer-outcome rule (8 Yes of 370) and is consistent.

## What the third week bought, 27 September 2026

The third complete week (19 to 27 September, an eight-day harvest tiled against the second
with a one-day overlap deduplicated on market and horizon) added 8,822 markets and 18,809
quote–outcome pairs. The harvest found 10,078 eligible markets in eight days, in line with
the previous week's 8,764 in seven, so it was not truncated.

**The band flagged in advance has now been decided.** On 20 September the 65 to 85 per cent
band at thirty days read 74.1 per cent quoted against 39.1 per cent realised on n = 23, below
the floor, and was put on the record as the one to watch before the sample could settle it.
It has now cleared both sample-size rules, and the gap held:

```
RELIABILITY -- quote taken 30 days before resolution   (n = 909)
     quoted band     n  mean quote  realised           95% CI   verdict
           0%-5%   142       1.1%      2.1% [ 0.7%,  6.0%]   n ok but only 3 of the rarer outcome -- no verdict
          5%-15%    74       9.8%     10.8% [ 5.6%, 19.9%]   consistent with the quote
         15%-35%   146      25.4%     29.5% [22.7%, 37.3%]   consistent with the quote
         35%-65%   475      48.7%     44.4% [40.0%, 48.9%]   consistent with the quote
         65%-85%    39      72.7%     46.2% [31.6%, 61.4%]   market OVERPRICED this band
         85%-95%    20      89.7%     95.0% [76.4%, 99.1%]   too few to judge (n<30)
        95%-100%    13      96.8%     92.3% [66.7%, 98.6%]   too few to judge (n<30)
```

The Wilson interval assumes 39 independent markets, and they are not: six are Emmys
categories on one night, three are over/under lines on one Rays–Yankees game (all three
resolved No together), three are the Swedish election. Grouping the 39 into 24 events and
resampling events rather than markets, the quote-minus-outcome gap of 26.6 points has a
95 per cent cluster-bootstrap interval of 9.3 to 43.5 points. It still excludes zero, so the
verdict survives the obvious objection. It is also the direction of the headline
(favourites overpriced), and the largest single miscalibration in the study, so it deserves
the most suspicion: 24 events is a small number, and the grouping was done by hand.

**The thirty-day low bands stayed consistent** (5 to 15 and 15 to 35 per cent), so at a month
out the overshoot is visible on the favourite side but not yet on the longshot side.

**Two more bands moved.** At seven days the 0 to 5 per cent band cleared the rarer-outcome
rule (12 Yes of 419) and reads consistent with the quote. At one hour the 0 to 5 per cent
band flipped from consistent to *underpriced* (0.6 per cent quoted, 1.1 per cent realised,
n = 2,900), so the one-hour longshot side now matches the one-day side all the way down.

## What the second week bought, 20 September 2026

The second complete week (12 to 20 September, tiled against the first with a one-day
overlap deduplicated on market and horizon) roughly doubled every horizon. Two things
changed that are worth stating separately from the headline.

**The thirty-day horizon became partly testable.** It was the thinnest horizon in the
one-week sample, with n = 167 and a verdict in exactly one band. It now holds n = 498,
and the 5 to 15 and 15 to 35 per cent bands have cleared both sample-size rules for the
first time:

```
RELIABILITY -- quote taken 30 days before resolution   (n = 498)
     quoted band     n  mean quote  realised           95% CI   verdict
           0%-5%   109       1.1%      1.8% [ 0.5%,  6.4%]   n ok but only 2 of the rarer outcome -- no verdict
          5%-15%    48      10.5%     14.6% [ 7.2%, 27.2%]   consistent with the quote
         15%-35%    84      24.5%     32.1% [23.1%, 42.7%]   consistent with the quote
         35%-65%   206      48.0%     49.5% [42.8%, 56.3%]   consistent with the quote
         65%-85%    23      74.1%     39.1% [22.2%, 59.2%]   too few to judge (n<30)
         85%-95%    16      89.5%    100.0% [80.6%,100.0%]   too few to judge (n<30)
        95%-100%    12      96.8%     91.7% [64.6%, 98.5%]   too few to judge (n<30)
```

Both verdicts are *consistent with the quote*. That is a real result and it cuts against
the headline: the overshoot toward the extremes that is clear a day and an hour out is
not yet visible a month out, where the same bands sit inside their intervals. The
intervals at thirty days are still wide enough that a one-day-sized effect would fit
inside them, so this is not yet evidence the effect is absent at long horizons, only that
it has not appeared.

The 65 to 85 band at thirty days is the one to watch: 74.1 per cent quoted against 39.1
per cent realised, which would be the largest miscalibration anywhere in the study, on
n = 23. It is below the n floor and gets no verdict. Two more weeks should settle it, and
I am flagging it now so that it is on the record before the sample decides it, rather
than after.

**One band flipped at seven days.** The 5 to 15 per cent band moved from *consistent*
(n = 292) to *underpriced* (n = 612), which extends the one-day shape one horizon further
out.

## Correction, 2 December 2026: the backtest had the No payoff backwards

The first version of `backtest.py`, published 2 November 2026, reported that the strategy loses money.
That result is withdrawn.

**What was wrong.** A No contract costs one minus the Yes price. With Yes quoted at 0.90, No costs 0.10: it
makes 0.90 if the market resolves No and loses 0.10 if it resolves Yes. The payoff function had those two
amounts the wrong way round, so it credited 0.10 and charged 0.90. Every Yes bet was right and every No bet
was wrong.

**What it changed.** On the same 5,879 events, the first six harvests, at seven days and a half-spread of 0.01:

| | PnL per contract | 95% event-clustered bootstrap |
|---|---:|---|
| Published | −0.0380 | −0.0511 to −0.0257 |
| Corrected | **+0.0199** | +0.0072 to +0.0322 |

At a half-spread of 0.02 the corrected figure is +0.0099 with an interval that includes zero, and at 0.03 it is zero.

**What is withdrawn with it.** Three explanations I built on the wrong number: that the overpriced half of the
pattern reverses out of sample, that selling the overpriced bands loses 0.48 to 0.76 per contract, and that
always-No makes a large profit on the same bets. I also called the figures PnL per unit staked. They are per contract.
The reliability results do not use this code and are unchanged.

**Why I missed it.** The output carried a warning I did not read: raising the cost made the No bets look better,
which is impossible. I also wrote an explanation for the loss instead of checking one bet by hand, and there were
no tests.

**The fix.** The payoff is written as cost and win, in one place, and `tests/test_backtest.py` checks all four
cases by hand, that Yes and No at the same price cancel, that a fair price earns nothing, and that a higher
half-spread always costs exactly that much. Those tests fail on the old version.

## Correction, 12 September 2026: the sample was not the venue

The 7 September version of this study fixed one truncation and missed a second, larger
one. Its headline, that the market is well calibrated at one day and overpriced at
65 to 95 per cent in the last hour, described a sample that does not represent
Polymarket. That headline is withdrawn.

**What was wrong.** Gamma refuses any `offset` of 2,100 or more with HTTP 422. A window
holding more than 2,100 matching markets therefore returns exactly the first 2,100 and
then errors, and the pagination guard added on 7 September read that hard refusal as the
end of the data. Every harvest reported exactly 2,100 eligible markets, which should
have been the giveaway.

**Why it was not harmless.** Gamma returns markets in ascending id order, so the 2,100
were not a random subsample. They were the lowest-id, earliest-created markets in the
window. Measured on 12 September:

* A single 24-hour slice holds about 1,100 eligible markets, and a complete 7-day harvest
  found 8,595, so a 30-day window holds more than 30,000. The harvest saw about 6 to 7
  per cent of it.
* For the day 9 to 10 September, the complete enumeration has 1,227 markets. The
  truncated harvest captured **6** of them.
* The populations differ in kind. The complete day is dominated by short-dated recurring
  markets (Bitcoin price, football, CS2, MLS, ATP tennis) with median volume $35,896.
  The six captured were long-lived "who will" and "will" questions with median volume
  $172,844.

So the 7 September result, and the cumulative series below it, is a statement about
long-lived, early-created, high-volume questions. It may be a true statement about
those, but it is not a statement about the venue.

**The fix.** `fetch_markets` now splits the window recursively until every slice
completes on its own terms rather than against the offset cap, and deduplicates on
market id across slice boundaries. A slice that still hits the cap at the 15-minute
floor is reported as truncated. The harvest now also survives a network drop instead of
losing the run; it did not, the first time the complete harvest was attempted.

This is the second time the same function has silently under-read the window, by a
different mechanism each time, and both times the short read looked complete. The
lesson I am taking is that a sweep has to be checked against an independent count, not
just against its own error handling.

## Correction, 7 September 2026: the first version of this study was wrong

The first version of this study, published 30 August 2026, concluded that **no
probability band is testable in a one-month window**. That conclusion was an artefact
of a bug in my own harvester, not a property of the venue, and it is now withdrawn.

`fetch_markets` paginates Gamma and caught any exception from a page request as a
signal to stop, on the reasoning that Gamma 500s on deep offsets rather than returning
an empty page. It does, but it also 500s *intermittently* at shallow offsets. A
transient failure at offset 300 therefore ended the sweep silently and looked exactly
like a completed one. The harvest reported 300 eligible markets for a window that
actually held 2,100, and every downstream conclusion inherited that 7x undercount.

Two headline claims died with it:

* **"No band is testable in one month" is false.** A single complete 30-day window,
  analysed on its own, already gives a verdict in six of seven bands at the one-day
  horizon, and finds the 65–85 per cent band overpriced there. It was never necessary to accumulate forward to make the middle of the range
  testable; it was necessary to read the whole window.
* **"Half of all quotes sit below five per cent" is false.** That was 53 per cent of
  the truncated sample. In the complete sweep it is 27 per cent at the one-day horizon.
  The longshot skew is real but roughly half the size the first version reported.

The pagination bug is fixed: a failed page is now probed at further offsets before the
sweep is allowed to conclude, unrecovered gaps are recorded, and an incomplete sweep
says so loudly instead of returning a short read that looks complete. The survivorship
figures the analysis prints are now read from `harvest_stats.json` rather than
hard-coded, which is how the stale numbers survived as long as they did.

I have left this section in rather than quietly restating the result, because the
kill was the point of the exercise.

## Where the market is miscalibrated

```
RELIABILITY -- quote taken 1 day before resolution   (n = 29529)
     quoted band     n  mean quote  realised           95% CI   verdict
           0%-5%  2078       1.5%      2.9% [ 2.3%,  3.8%]   market UNDERPRICED this band
          5%-15%  1651       9.6%     17.6% [15.9%, 19.5%]   market UNDERPRICED this band
         15%-35%  3945      25.6%     33.8% [32.3%, 35.3%]   market UNDERPRICED this band
         35%-65% 19093      49.9%     49.9% [49.2%, 50.6%]   consistent with the quote
         65%-85%  1787      73.3%     69.6% [67.4%, 71.7%]   market OVERPRICED this band
         85%-95%   509      90.2%     83.5% [80.0%, 86.5%]   market OVERPRICED this band
        95%-100%   466      98.1%     97.0% [95.0%, 98.2%]   consistent with the quote
```

```
RELIABILITY -- quote taken 1 hour before resolution   (n = 29823)
     quoted band     n  mean quote  realised           95% CI   verdict
           0%-5%  4224       0.6%      0.9% [ 0.7%,  1.2%]   market UNDERPRICED this band
          5%-15%  1375       9.7%     17.3% [15.4%, 19.4%]   market UNDERPRICED this band
         15%-35%  3147      25.5%     33.8% [32.2%, 35.5%]   market UNDERPRICED this band
         35%-65% 16771      49.9%     50.0% [49.3%, 50.8%]   consistent with the quote
         65%-85%  1410      73.9%     65.0% [62.5%, 67.5%]   market OVERPRICED this band
         85%-95%   492      90.3%     83.3% [79.8%, 86.4%]   market OVERPRICED this band
        95%-100%  2404      99.5%     99.2% [98.8%, 99.5%]   consistent with the quote
```

**By market family** (computed on the two-week sample of 20 September and not yet
re-run on four weeks). About 5,800 of the 14,400 observations at the one-day horizon then were
crypto price markets, nearly all quoted between 35 and 65 per cent. Excluding them
leaves the shape intact, so it is not a Bitcoin artefact:

| 1 day before, crypto excluded | n | mean quote | realised | 95% CI | verdict |
|---|---:|---:|---:|---|---|
| 0–5% | 684 | 1.8% | 4.1% | [2.8%, 5.9%] | underpriced |
| 5–15% | 838 | 9.5% | 17.7% | [15.2%, 20.4%] | underpriced |
| 15–35% | 1,976 | 25.6% | 32.7% | [30.7%, 34.8%] | underpriced |
| 35–65% | 3,942 | 49.1% | 51.8% | [50.2%, 53.3%] | underpriced |
| 65–85% | 836 | 73.4% | 68.1% | [64.8%, 71.1%] | overpriced |
| 85–95% | 225 | 90.2% | 84.9% | [79.6%, 89.0%] | overpriced |
| 95–100% | 120 | 97.1% | 92.5% | [86.4%, 96.0%] | overpriced |

The 35 to 65 band crosses into "underpriced" here for the first time, but on a 2.7
point gap with a lower bound 1.1 points clear of the mean quote. On a sample this size
almost any real asymmetry will clear the interval, and this one is small enough that I
would not report it as a finding separate from the overall shape.

Within that, sports and esports markets show it most strongly: at one day every band
from 5 to 100 per cent is miscalibrated in this direction except 35 to 65. The crypto markets on their own look slightly overpriced in the
35 to 65 band (50.4 per cent quoted, 47.6 per cent realised), but that is "Up" resolving
less often than priced during one week of Bitcoin, which is a single correlated draw, not
a calibration finding.

The 7 September version called its (smaller, truncated) version of this pattern "the
classic favourite–longshot bias". That label was backwards. The classic bias in betting
markets is longshots *overpriced*; here longshots are *underpriced* and favourites
overpriced, which is prices overshooting toward the extremes.

## What could explain it

1. **Quote noise, which would make it an artefact.** If a quote is the true probability
   plus noise, bucketing by the noisy quote sends markets with positive noise into the
   high bands and negative noise into the low bands, and outcomes then regress toward the
   middle. That is exactly this shape, with no mispricing at all. Hourly mid-quotes on
   thin books, and sports markets quoted mid-game, are noisy. This explanation has not
   been ruled out and is the first thing to test.
2. **Genuine overreaction** in fast-moving, retail-heavy markets, which would be a real
   and possibly persistent effect.

Separating them needs quotes that are less noisy for the same markets: finer history
fidelity, time-averaged quotes around each horizon, or executed trade prices. If the
shape shrinks as the quote gets cleaner, it was noise.

## Two sample-size rules, and why both are needed

1. **n ≥ 30 per band.** Coverage is a proportion estimated from n points and carries
   its own uncertainty; below about thirty, the Wilson interval is wider than any
   effect worth detecting.
2. **≥ 5 of each outcome per band.** This one still does most of the work at the tails.
   It caught a false positive in an earlier version of this analysis: the 0–5 per cent
   band at the one-hour horizon had n = 107 and *looked* significantly underpriced,
   0.49 per cent quoted against 1.87 per cent realised, with a Wilson lower bound
   clearing the mean quote by 0.02 percentage points. But k = 2. The entire result
   rested on two markets resolving Yes. The rule refuses a verdict on any band with
   fewer than five of the rarer outcome, and on the current sample it still withholds a
   verdict on the 95 to 100 band at thirty days (n = 346, k = 2). The 95 to 100 band at
   seven days was withheld the same way for five weeks, at n = 170 with two of the rarer
   outcome, when it would have looked decisively well calibrated on n alone; it cleared on
   19 October at n = 260, k = 5, and reads consistent. The 85 to 95 band at thirty days
   cleared on 9 November at n = 162, k = 7, but only because of the 4 November midterms;
   without them it is n = 61, k = 3, still under the rule.
   (The 0 to 5 band at thirty days, withheld until 27 September at k = 3, cleared at
   k = 8 and also reads consistent.)

## The earlier, truncated series

`observations.csv` and `markets.csv` hold the merged harvests of 30 August, 7 September
and 12 September: **2,990 markets, 7,121 quote–outcome pairs**. Every one of those
harvests was truncated, so the series describes long-lived, early-created, high-volume
questions rather than the venue. It is kept, frozen, because it is the sample the
withdrawn results were computed on, and because as a description of that subpopulation
it may still be useful. It cannot be extended: the fixed harvester no longer reproduces
the truncation. Its output is in `results_truncated_series.txt` and
`reliability_truncated.png`.

## Limitations, stated because they bound the conclusion

1. **Nine harvests.** The headline rests on nine complete, consecutive harvests of
   resolutions, 6 September to 25 November. The second week was the minimum this study set
   for calling the shape persistent, and the shape held through the third to ninth.
   Event clustering does not capture shocks shared across events: the 4 November midterms
   are hundreds of separate events that move as one, which is why the seventh harvest's
   upper-tail changes are reported with and without that day. Consecutive is not the same as independent, though: the weeks share
   the same recurring market families and much of the same news flow, so this is weaker
   evidence than weeks drawn months apart would be.
2. **Rolling ~30-day window.** The CLOB price-history endpoint serves history only for
   recently closed markets (measured 30 August 2026 on samples of eight: August 8/8,
   July 0/8, June 0/8). Data cannot be back-filled; a week not harvested is lost.
3. **Survivorship is now small.** In the most recent harvest (30 days, to 25 November), of 41,430
   eligible markets 160 were dropped for not settling to a clean binary, 825 for lack of
   served history, and none to a network failure. On 16 November (30 days), of 42,814
   eligible, the figures were 161, 981 and 0; on 9 November (22 days), of 32,555, they
   were 117, 263 and 0. In the 19 October harvest (ten days), of
   13,685 eligible, the figures were 59, 14 and 0. In the 10 October harvest, of 8,546
   eligible, the figures were 50, 1 and 0; on 4 October, of 10,423, they were 54, 46 and 0;
   the week before, of 10,078 eligible, 58, 1 and 0; the two weeks before that, of 8,764 and 8,595, they were
   31, 6, 1 and 39, 8, 1.
4. **Observations are not independent.** Crypto up/down markets on the same underlying
   and hour move together, and sports markets on one fixture are mutually exclusive, so
   the effective sample is far smaller than the row count and every interval here is
   optimistic.
5. **Mid-quotes, not executable prices.** Spread and fees are not modelled; nothing here
   is a tradable edge.
6. **Resolution time is `endDate`.** Horizons are measured back from the listed end date,
   which for some sports markets is not the moment the outcome became known.
7. **Polymarket only.** Kalshi's API is not reachable from a UK connection (TLS handshake
   failure), so no cross-venue comparison is claimed.

## Running it

```bash
python3 harvest.py --days 7 --min-volume 10000 --out observations_complete_$(date +%Y%m%d).csv --markets-out markets_complete_$(date +%Y%m%d).csv
# merge into observations_complete.csv / markets_complete.csv, deduplicating on (market_id, horizon_hours)
python3 analyse.py --obs observations_complete.csv --markets markets_complete.csv > results.txt
```

Run weekly with `--days 7` so consecutive harvests tile the timeline (or `--days 8` for a
one-day overlap, which the merge deduplicates; the 27 September and 4 October harvests did this, the 10 October harvest ran `--days 7` six days after the last one, the 19 October harvest ran `--days 10` nine days after it, the 9 November harvest ran `--days 22` three weeks after that, and the 16 November harvest ran `--days 30` a week later, deduplicating the 23-day overlap). Check the eligible
count against the previous week before merging: the harvest on 19 September ended at
offset 1,000 on a transient network failure and returned 900 eligible against the
previous week's 8,595. It said so in a `WARNING` line and its counts were a lower bound,
but a tenth of the expected volume is the cheaper check. That harvest was discarded and
re-run rather than merged. With the offset cap
handled, a 30-day window is more than 30,000 markets and several hours of history requests;
a 7-day window is about 8,600 markets and a little over an hour.

No dependencies beyond the standard library, except matplotlib for the figure and pytest for the tests.

## Files

| File | What it is |
|---|---|
| `backtest.py`, `results_backtest.txt` | Walk-forward backtest at assumed half-spreads, and its output (corrected 2 December) |
| `tests/test_backtest.py` | Tests for the backtest: payoff by hand, costs, trade direction, no use of later rows |
| `harvest.py` | Pulls resolved markets and their price paths; splits the window to get under Gamma's offset cap, and documents both truncation failures |
| `analyse.py` | Reliability bands with Wilson intervals, Brier score with Murphy decomposition, both sample-size rules |
| `observations_complete.csv`, `markets_complete.csv` | The complete sample (headline) |
| `observations.csv`, `markets.csv` | The earlier truncated series, frozen |
| `*_YYYYMMDD.csv` | Raw output of each individual harvest |
| `harvest_stats.json` | Eligible/kept/dropped counts from the most recent harvest |
| `results.txt`, `reliability.png` | Analysis of the complete sample |
| `results_truncated_series.txt`, `reliability_truncated.png` | Analysis of the truncated series |
