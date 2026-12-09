"""Statistical evidence calculator: t-stat, years-to-trust, variant hurdle, CI on the mean.

Modes:
  --sharpe S --years Y [--variants V]
  --mean M --std S --obs N [--variants V]     (per-period mean/std, N observations)
"""
import argparse
import math


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--sharpe", type=float)
    p.add_argument("--years", type=float)
    p.add_argument("--mean", type=float, help="per-period mean return")
    p.add_argument("--std", type=float, help="per-period std of returns")
    p.add_argument("--obs", type=int, help="number of observations")
    p.add_argument("--variants", type=int, default=1, help="variants tried (multiple-testing hurdle)")
    p.add_argument("--synthetic", action="store_true", help="smoke demo with fixed example inputs")
    a = p.parse_args()
    if getattr(a, "synthetic", False):
        a.sharpe, a.years, a.variants = 0.8, 3, 20

    if a.sharpe is not None and a.years:
        t = a.sharpe * math.sqrt(a.years)
        print(f"t-stat = {a.sharpe:g} x sqrt({a.years:g}) = {t:.2f}")
        print(f"years needed to trust this Sharpe: (2/{a.sharpe:g})^2 = {(2 / a.sharpe) ** 2:.1f}")
    elif a.mean is not None and a.std and a.obs:
        se = a.std / math.sqrt(a.obs)
        t = a.mean / se
        lo, hi = a.mean - 1.96 * se, a.mean + 1.96 * se
        print(f"t-stat = {t:.2f}  (mean {a.mean:g}, SE {se:.2g})")
        print(f"95% CI on mean: [{lo:.4g}, {hi:.4g}]  {'includes ZERO' if lo < 0 < hi else 'excludes zero'}")
        if a.std > 0:
            ann_sharpe = a.mean / a.std * math.sqrt(252)
            print(f"annualised Sharpe (252d): {ann_sharpe:.2f}")
    else:
        p.error("needs --sharpe/--years or --mean/--std/--obs")

    hurdle = 2.0 if a.variants <= 5 else 3.0
    print(f"variants tried: {a.variants} -> significance hurdle t > {hurdle:g} "
          f"({'bare minimum' if hurdle == 2 else 'multiple-testing adjusted'})")


if __name__ == "__main__":
    main()
