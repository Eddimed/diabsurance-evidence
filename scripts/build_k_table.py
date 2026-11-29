"""
Rebuild knowledge/actuarial/dav_2008_t_vs_population_k.csv.

Emits the re-basing factor k = q_population / q_DAV2008T for EACH of the three
DAV 2008 T standard classes (Aggregat / Nichtraucher / Raucher) x three sexes
(m / f / unisex 50-50 blend).

WHY ALL THREE DENOMINATORS. Individually underwritten German term life does not
price off the Aggregat -- smoking is asked on the health questionnaire and the
applicant pays the R or the NR rate. The Aggregat is a derived blend (under an
assumed Raucheranteil) used for collective / no-underwriting business and as the
DAV reference table; it is also DAV 2021 I's active-life mortality basis on the
BU side. For an individual applicant the correct denominator is NR or R.

WHY IT IS NOT CALLED A "SELECTION FACTOR". Against the Aggregat the
ratio is approximately underwriting selection. Against NR it is selection PLUS
the smoking-mix difference (the general population is ~30% smokers at these
ages; the NR class is 0%). Against R it runs BELOW 1.0 -- the general population
has lower mortality than an insured smoker, which is arithmetic, not negative
selection. The honest name is a re-basing factor to a NAMED standard class.

INPUTS (both already in the repo, no network access needed):
  - the q_pop column of the existing k table: Eurostat demo_mlifetable PROBDEATH,
    Germany, mean of 2001-2004 (DAV 2008 T's own observation window, so the ratio
    carries no secular-trend component)
  - dav_2008_t_qx.csv: DAV 2008 T Sterblichkeit 2. Ordnung, all three classes

CAVEAT that must travel with the NR and R columns: DAV 2008 T R and NR are
DERIVED from the Aggregat under an assumed Raucheranteil and Uebersterblichkeit,
not independently observed. k_nichtraucher inherits those assumptions -- it is
the same data split, not new data. The DAV itself prices that estimation risk at
+10 pp of Irrtumszuschlag for sub-tables (see A5b in hr_to_premium_bridge.md).

PRECISION NOTE. k is computed from the 6-dp qx stored in this repo, so the CSV is
verifiable from its own columns. Computing k from full-precision Eurostat qx
instead differs by at most 0.0023 at any age in 18-75; the core-band means agree
to four decimals (unisex 1.5406 vs 1.5408).

Run (from repo root):
    python scripts/build_k_table.py
"""

from __future__ import annotations

import csv
import os

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K_CSV = os.path.join(REPO, "knowledge", "actuarial", "dav_2008_t_vs_population_k.csv")
QX_CSV = os.path.join(REPO, "knowledge", "actuarial", "dav_2008_t_qx.csv")

CLASSES = {
    "aggregat": "q2_aggregat",
    "nichtraucher": "q2_nichtraucher",
    "raucher": "q2_raucher",
}


def main() -> None:
    # Population qx comes from the existing table (Eurostat, 2001-04 mean).
    pop: dict[tuple[str, int], float] = {}
    n_years: dict[tuple[str, int], str] = {}
    with open(K_CSV, encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            key = (row["sex"], int(row["age"]))
            pop[key] = float(row["q_pop_de_2001_2004"])
            n_years[key] = row["n_years_averaged"]

    # DAV qx, all three standard classes, 2. Ordnung.
    dav: dict[tuple[str, int], dict[str, float]] = {}
    with open(QX_CSV, encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            dav[(row["sex"], int(row["age"]))] = {
                name: float(row[col]) for name, col in CLASSES.items()
            }

    ages = sorted({a for _, a in pop})
    out_rows = []
    for sex in ("m", "f", "u"):
        for age in ages:
            if (sex, age) not in pop:
                continue
            # Unisex is a 50/50 BLEND OF qx, then one ratio -- not the average of
            # the two sexes' k values. Unisex pricing blends the mortality and
            # then applies a single relativity, so ratio-of-averages is the
            # construction with pricing meaning; average-of-ratios has none.
            if sex == "u":
                q_dav = {
                    name: (dav[("m", age)][name] + dav[("f", age)][name]) / 2
                    for name in CLASSES
                }
            else:
                q_dav = dav[(sex, age)]

            # Divide the ROUNDED values, not the full-precision ones, so that
            # every k in the file reproduces exactly from the two qx columns
            # printed beside it. Without this the unisex rows in particular fail
            # a self-check, because their blend is rounded after the division.
            q_pop = round(pop[(sex, age)], 6)
            row = {
                "sex": sex,
                "age": age,
                "q_pop_de_2001_2004": f"{q_pop:.6f}",
                "n_years_averaged": n_years[(sex, age)],
            }
            for name in CLASSES:
                q = round(q_dav[name], 6)
                row[f"q_dav2008t_2ordnung_{name}"] = f"{q:.6f}"
                row[f"k_{name}"] = f"{q_pop / q:.4f}" if q else ""
            out_rows.append(row)

    cols = ["sex", "age", "q_pop_de_2001_2004"]
    for name in CLASSES:
        cols += [f"q_dav2008t_2ordnung_{name}", f"k_{name}"]
    cols.append("n_years_averaged")

    with open(K_CSV, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(out_rows)

    print(f"Wrote {len(out_rows)} rows to {K_CSV}")

    # Report the core-band means the memo quotes, so a rebuild surfaces any drift.
    print("\nUnisex means over ages 30-55 (the Risikoleben core):")
    idx = {(r["sex"], int(r["age"])): r for r in out_rows}
    for name in CLASSES:
        vals = [float(idx[("u", a)][f"k_{name}"]) for a in range(30, 56)]
        print(f"  k_{name:13} {sum(vals) / len(vals):.2f}")


if __name__ == "__main__":
    main()
