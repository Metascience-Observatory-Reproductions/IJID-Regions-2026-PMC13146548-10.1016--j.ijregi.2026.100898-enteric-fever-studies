"""Regenerate Table 1 of PMC13146548 from seed 42 (NumPy's legacy generator and Python's random module).

Paper: "Epidemiologic trends, diagnostic limitations, and public health challenges of enteric fever
in sub-Saharan Africa: A narrative review", IJID Regions 19 (2026) 100898.
https://doi.org/10.1016/j.ijregi.2026.100898

Table 1 ("Characteristics of included studies (n = 40) ...", transcribed in table1.csv) prints 39
rows. This script draws 40 rows and compares generated rows 1-39 with the 39 printed rows, column
by column:
  Year, Sample size, Total prevalence rate (%)  -- np.random, seed 42, in that order
  Country, Key findings, Diagnostic method      -- random.choices, seed 42, in that order
  Prevalence in children / adult males / adult females (%)
                                                -- round(total, 2) * random.uniform(0.8, 1.2),
                                                   one row at a time, after the three choices
Generated row 0 is not in the published table. The Author(s) column is not reproduced.

Run:  python replay.py      (needs only numpy; writes compare.csv; exits non-zero on any mismatch)
"""

import csv
import random
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 40

# --- the generating recipe -------------------------------------------------------------------
np.random.seed(42)
random.seed(42)

words = [0]                                      # 32-bit words used so far (MT19937 position)
year = np.random.randint(2000, 2025, N)          # 32-bit words 0-57
words.append(np.random.get_state()[2])
total = np.random.uniform(1.5, 15, N)            # doubles 29-68 (words 58-137)
words.append(np.random.get_state()[2])
sample = np.random.randint(150, 1500, N)         # words 138-197
words.append(np.random.get_state()[2])

COUNTRIES = ["Nigeria", "Ghana", "Kenya", "Uganda", "Tanzania", "DR Congo", "Ethiopia",
             "Senegal", "Zambia", "Zimbabwe", "Cameroon", "Mozambique"]
FINDINGS = ["High incidence in children under 15", "Limited diagnostic capacity in rural hospitals",
            "Rising antimicrobial resistance observed", "Improved outcomes with vaccination coverage",
            "Over-reliance on Widal test noted", "Inadequate surveillance infrastructure",
            "Seasonal peaks linked with rainy seasons"]
METHODS = ["Blood culture", "Widal test", "PCR", "Typhidot", "Clinical diagnosis",
           "Widal + Blood culture", "PCR + Blood culture"]
country = random.choices(COUNTRIES, k=N)         # random() draws 0-39
finding = random.choices(FINDINGS, k=N)          # random() draws 40-79
method = random.choices(METHODS, k=N)            # random() draws 80-119

sub = []                                         # random() draws 120-239, three per row
for i in range(N):
    t = round(float(total[i]), 2)
    sub.append([t * random.uniform(0.8, 1.2) for _ in ("children", "males", "females")])

# --- compare with the published table --------------------------------------------------------
rows = list(csv.DictReader(open(HERE / "table1.csv", encoding="utf-8")))
assert len(rows) == 39
COLS = ["Year", "Country", "Sample size", "Key findings", "Diagnostic method",
        "Prevalence in children (%)", "Prevalence in adult males (%)",
        "Prevalence in adult females (%)", "Total prevalence rate (%)"]


def generated(g, col):
    """exact generator output for generated row g, and the value as printed (rounded)."""
    if col == "Year":
        return int(year[g]), int(year[g])
    if col == "Sample size":
        return int(sample[g]), int(sample[g])
    if col == "Country":
        return country[g], country[g]
    if col == "Key findings":
        return finding[g], finding[g]
    if col == "Diagnostic method":
        return method[g], method[g]
    if col == "Total prevalence rate (%)":
        x = float(total[g])
        return x, round(x, 2)
    x = sub[g][COLS.index(col) - 5]
    return x, round(x, 2)


out, tally = [], {c: 0 for c in COLS}
for i, r in enumerate(rows):
    g = i + 1                                    # published row i = generated row i + 1
    rec = {"table_row": i + 1, "generated_row": g, "Author(s)": r["Author(s)"]}
    for col in COLS:
        exact, printed = generated(g, col)
        pub = r[col]
        if isinstance(exact, str):
            ok = pub == exact
            gs, ds = exact, ""
        elif isinstance(exact, int):
            ok = int(pub) == exact
            gs, ds = str(exact), ("0" if int(pub) == exact else f"{int(pub) - exact:.2e}")
        else:
            ok = float(pub) == printed
            d = float(pub) - exact
            gs, ds = repr(exact), ("0" if d == 0 else f"{d:.2e}")
        tally[col] += ok
        rec[f"{col}_published"], rec[f"{col}_generated"], rec[f"{col}_diff"] = pub, gs, ds
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for col in COLS:
    print(f"{col}: {tally[col]} of {len(rows)}")
print(f"NumPy 32-bit words used: years {words[0]}-{words[1] - 1}, total prevalence {words[1]}-{words[2] - 1}, "
      f"sample sizes {words[2]}-{words[3] - 1}")
print("Generated row 0 (not in the published table): "
      f"{year[0]}, {country[0]}, {sample[0]}, {finding[0]}, {method[0]}, "
      + ", ".join(f"{round(x, 2)}" for x in sub[0]) + f", {round(float(total[0]), 2)}")

# the sample-size call's upper bound is not pinned down by the table: report the range that works
ok_hi = []
for hi in range(1392, 2049):
    rs = np.random.RandomState(42)
    rs.randint(2000, 2025, N)
    rs.uniform(1.5, 15, N)
    s = rs.randint(150, hi, N)
    if all(int(r["Sample size"]) == s[i + 1] for i, r in enumerate(rows)):
        ok_hi.append(hi)
print(f"randint(150, hi) reproduces the sample sizes for hi = {ok_hi[0]}-{ok_hi[-1]} "
      f"({len(ok_hi)} values, contiguous: {ok_hi == list(range(ok_hi[0], ok_hi[-1] + 1))})")

# the subgroups multiply the total as rounded to 2 decimals; the unrounded total does worse
random.seed(42)
for _ in range(3):
    random.choices(range(7), k=N)                # same 120 random() draws as the three choices
unr = [[float(total[i]) * random.uniform(0.8, 1.2) for _ in range(3)] for i in range(N)]
hit = sum(round(unr[i + 1][j], 2) == float(r[c]) for i, r in enumerate(rows) for j, c in enumerate(COLS[5:8]))
print(f"subgroup cells reproduced if the unrounded total is used instead: {hit} of {3 * len(rows)}")

ok, n = sum(tally.values()), len(rows) * len(COLS)
print(f"\n{ok} of {n} published cells reproduced exactly (39 rows x 9 columns; Author(s) not reproduced).")
sys.exit(0 if ok == n else 1)
