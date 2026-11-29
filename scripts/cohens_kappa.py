"""
Cohen's kappa for the title-and-abstract screening decisions.

Reads the two reviewers' independent include/exclude calls over the records
that both reviewers screened, builds the 2x2 agreement table, and reports
Cohen's kappa with a large-sample 95% confidence interval.

Usage:
    python cohens_kappa.py
"""
import csv
import math
import os

DATA = os.path.join(os.path.dirname(__file__), "..", "data",
                    "paired_screening_decisions.csv")


def load_pairs(path):
    pairs = []
    with open(path, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            pairs.append((row["AE"].strip(), row["SPJ"].strip()))
    return pairs


def two_by_two(pairs):
    a = b = c = d = 0  # a: both include, d: both exclude
    for ae, spj in pairs:
        if ae == "Include" and spj == "Include":
            a += 1
        elif ae == "Include" and spj == "Exclude":
            b += 1
        elif ae == "Exclude" and spj == "Include":
            c += 1
        else:
            d += 1
    return a, b, c, d


def cohens_kappa(a, b, c, d):
    n = a + b + c + d
    po = (a + d) / n
    p_ae_inc = (a + b) / n
    p_spj_inc = (a + c) / n
    pe = p_ae_inc * p_spj_inc + (1 - p_ae_inc) * (1 - p_spj_inc)
    kappa = (po - pe) / (1 - pe)
    se = math.sqrt(po * (1 - po) / (n * (1 - pe) ** 2))
    return kappa, se, po, pe, n


if __name__ == "__main__":
    pairs = load_pairs(DATA)
    a, b, c, d = two_by_two(pairs)
    kappa, se, po, pe, n = cohens_kappa(a, b, c, d)
    lo, hi = kappa - 1.96 * se, min(1.0, kappa + 1.96 * se)

    print("Records screened by both reviewers: %d" % n)
    print()
    print("                 S.P.J. Include   S.P.J. Exclude")
    print("A.E. Include          %4d            %4d" % (a, b))
    print("A.E. Exclude          %4d            %4d" % (c, d))
    print()
    print("Observed agreement : %.3f  (%d/%d)" % (po, a + d, n))
    print("Expected agreement : %.3f" % pe)
    print("Cohen's kappa      : %.2f  (95%% CI %.2f to %.2f)" % (kappa, lo, hi))
