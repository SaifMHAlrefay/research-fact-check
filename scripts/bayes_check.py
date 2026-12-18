"""Chance that a positive (or negative) result is correct, from prevalence and test accuracy."""
import argparse, sys


def calc(prevalence, sensitivity, fpr, n=1000):
    sick = n * prevalence
    healthy = n - sick
    tp = sick * sensitivity
    fp = healthy * fpr
    fn = sick - tp
    tn = healthy - fp
    ppv = tp / (tp + fp) if tp + fp else float("nan")
    npv = tn / (tn + fn) if tn + fn else float("nan")
    return dict(sick=sick, healthy=healthy, tp=tp, fp=fp, fn=fn, tn=tn, ppv=ppv, npv=npv)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prevalence", type=float, help="share of people with the condition, e.g. 0.01")
    ap.add_argument("--sensitivity", type=float, help="share of true cases the test detects, e.g. 0.9")
    ap.add_argument("--fpr", type=float, help="false-positive rate: share of healthy people flagged, e.g. 0.09")
    ap.add_argument("--n", type=int, default=1000, help="group size for the natural-frequency table")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        r = calc(0.01, 0.9, 0.09)
        assert abs(r["tp"] - 9) < 1e-9 and abs(r["fp"] - 89.1) < 1e-9
        assert abs(r["ppv"] - 0.0918) < 0.001
        print("selftest ok: P(condition | positive) = %.1f%%" % (100 * r["ppv"]))
        return
    if None in (a.prevalence, a.sensitivity, a.fpr):
        ap.error("give --prevalence, --sensitivity and --fpr (or --selftest)")
    for v in (a.prevalence, a.sensitivity, a.fpr):
        if not 0 <= v <= 1:
            sys.exit("values must be between 0 and 1")
    r = calc(a.prevalence, a.sensitivity, a.fpr, a.n)
    print(f"Out of {a.n} people: {r['sick']:.1f} have the condition, {r['healthy']:.1f} do not.")
    print(f"True positives {r['tp']:.1f}, false positives {r['fp']:.1f}, "
          f"false negatives {r['fn']:.1f}, true negatives {r['tn']:.1f}.")
    print(f"Chance a positive result is a true case (PPV): {100*r['ppv']:.1f}%")
    print(f"Chance a negative result is truly clear (NPV): {100*r['npv']:.2f}%")


if __name__ == "__main__":
    main()
