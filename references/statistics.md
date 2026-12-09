
# 📊 Statistics for traders

Statistics tells you whether your edge is real or luck, and how much data you need to know.

---

## Law of large numbers and the CLT

**Law of large numbers:** the average of many independent bets converges to the expected value. One great month tells you almost nothing; hundreds of trades start to.

**Central limit theorem:** averages of many random things are roughly normally distributed, which lets us build confidence intervals around a strategy's mean return.

📘 [Lesson 06 · LLN & CLT](https://hft.md/learn/lln-clt/) · [LLN formula](https://hft.md/formulas/probability/law-of-large-numbers/) · [CLT formula](https://hft.md/formulas/probability/central-limit-theorem/)

---

## Confidence intervals and t-statistics

The standard error of a mean shrinks with √n: SE = σ / √n.

For a strategy measured in years, a handy rule:

> **t-stat ≈ Sharpe ratio × √(number of years)**

| Annual Sharpe | Years for t = 2 | What that means |
|---|---|---|
| 2.0 | 1 | Strong edges show up fast |
| 1.0 | 4 | A good strategy needs years of evidence |
| 0.5 | 16 | Most published factors live here |
| 0.3 | 44 | You may never prove it from data alone |

So the time to “prove” an edge is roughly **(2 / Sharpe)² years**. A t-stat of 2 is the bare minimum, and after testing many ideas you need **more** (see multiple testing below).

📘 [Lesson 07 · Confidence intervals](https://hft.md/learn/confidence-intervals/) · [Standard error](https://hft.md/formulas/statistics/standard-error/) · [t-statistic](https://hft.md/formulas/statistics/t-statistic/) · [√n rule](https://hft.md/formulas/statistics/sqrt-n-rule/) · [p-value](https://hft.md/formulas/statistics/p-value/)

---

## Multiple testing (the silent killer)

Test 20 random strategies and, on average, one will look “significant at 5%” by pure luck. Test 1,000 parameter combinations and the best will look brilliant. This is **data snooping**, and it's the #1 reason backtests fail live.

Defences:
- Decide the hypothesis **before** looking at results; write it down.
- Keep an untouched **hold-out** period; look at it once.
- Raise the bar: many researchers argue a new factor needs t > 3, not t > 2.
- Count every variation you tried and report it.

More: backtesting pitfalls

---

## Regression

**Intuition:** find the straight line that best explains Y from X. In trading, used to estimate beta, hedge ratios, factor exposures and alpha.

y = α + β·x + ε

- **β (beta):** sensitivity. Stock beta to the market, hedge ratio in pairs trading.
- **α (alpha):** what's left after accounting for exposures. A real “edge” shows up as positive α with a decent t-stat.
- **R²:** fraction of variance explained.

📘 [Lesson 10 · Regression](https://hft.md/learn/regression/) · [OLS slope](https://hft.md/formulas/regression/ols-slope/) · [R²](https://hft.md/formulas/regression/r-squared/) · [Lesson 13 · Econometrics](https://hft.md/learn/econometrics/)

---

**Next:** ⏱️ Time series →
