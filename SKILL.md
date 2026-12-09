---
name: is-edge-real
description: Statistical evidence check for a claimed edge — t-stat (≈ Sharpe × √years), confidence interval on the mean, variant-count adjustment, drawdown/time-under-water context, and alpha/beta regression to expose hidden market exposure. Use when someone asks if a result is significant, real, or just luck/data-mining, or how many years a Sharpe needs to be trusted.
license: MIT (code) / CC BY 4.0 (prose) — see LICENSE
---

# Is the edge real?

## When to use / when not

- Use when: the question is statistical significance/evidence strength of a result.
- Do not use for: building the backtest (use `honest-backtest`); hostile code review (use `backtest-skeptic`); parameter search protocol (use `walk-forward-validation`).

## Bundled calculator

`scripts/evidence.py` (stdlib, offline):

```bash
python scripts/evidence.py --sharpe 0.8 --years 3 --variants 20
python scripts/evidence.py --mean 0.001 --std 0.01 --obs 750 --variants 5
```

Prints t-stat, time-to-trust ((2/Sharpe)² years), variant-adjusted hurdle, and a 95% CI on the mean where inputs allow. Run it and quote real output.

## Workflow

1. **Get the inputs**: sample length, Sharpe or mean/std/n, **how many variants were tried** (ask if unstated — assume the answer matters).
2. **Compute the t-stat**: t = Sharpe × √years. Bare minimum t > 2; with many variants tried demand t ≥ 3 (multiple-testing adjustment). State the years needed for trust: (2/Sharpe)².
3. **Check the interval, not just the point**: 95% CI on mean return — does it include zero? Wide CI on a short sample is the normal case; say so.
4. **Expose hidden beta**: regress strategy returns on the market (and relevant factors); if alpha ≈ 0 and beta ≈ market, the "edge" is just leveraged market exposure. Report alpha, beta, R².
5. **Context**: max drawdown, time under water, sub-period stability. A significant-but-unendurable drawdown still fails in practice.
6. **Verdict**: believable / promising-but-unproven (more data needed: X years) / indistinguishable from luck. Give the number that would change the verdict.

## Worked example

Calculator output (real): 't-stat = 0.8 x sqrt(3) = 1.39 / years needed: (2/0.8)^2 = 6.2 / variants tried: 20 -> hurdle t > 3 (multiple-testing adjusted)' — verdict: unproven, needs ~6 years at this Sharpe.

## Decision table

| Situation | Action |
|---|---|
| Request matches this skill's description | Follow the workflow above |
| Request fits a sibling skill better | Route there (see *When to use / when not*) |
| Run under `--synthetic` looks brilliant | Leakage/bug hunt before any real-data claim |
| Inputs missing (market, size, dates) | Ask one question; otherwise use stated defaults and say so |

## Failure modes

Quoting Sharpe without sample length; ignoring variant count; calling leveraged market beta 'alpha'.

## Troubleshooting

- **`ModuleNotFoundError: qtlib`** — run scripts from this repo (`python scripts/<name>.py ...`); qtlib is vendored beside them.
- **`No data downloaded`** — check tickers/internet, or run `--synthetic` offline.
- **Brilliant results on `--synthetic`** — that's leakage, not edge: hunt same-bar fills/full-sample stats before trusting real-data output.
- **NaN/empty early rows** — expected: long lookbacks need a burn-in period.
- **`--plot` PNGs** are written to your current directory.

## References

- `references/statistics.md` — LLN/CLT, t-stat table, multiple testing, regression.
- `references/metrics.md` — metrics definitions behind the inputs.
- `references/glossary.md` — plain-English terms, when present.
