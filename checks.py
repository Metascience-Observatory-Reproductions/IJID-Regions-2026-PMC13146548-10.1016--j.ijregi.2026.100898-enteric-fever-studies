"""Consistency checks on Table 1 of PMC13146548 that need no random-number generator.

Compares the published table (table1.csv) with the paper's own text and reference list. The
quoted sentences and the reference list below are transcribed from the article (Europe PMC XML,
PMC13146548). Run:  python checks.py
"""

import csv
import statistics
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "table1.csv", encoding="utf-8")))
CH, MA, FE, TO = ("Prevalence in children (%)", "Prevalence in adult males (%)",
                  "Prevalence in adult females (%)", "Total prevalence rate (%)")
val = lambda c: [float(r[c]) for r in rows]
ch, ma, fe, to = val(CH), val(MA), val(FE), val(TO)
n = len(rows)
k = 0


def head(title):
    global k
    k += 1
    print(f"\n{k}. {title}")


head("Number of studies")
print(f"   Table 1 caption: 'n = 40'; Methods/Results: 40 included studies. Rows printed: {n}.")

head("Studies per country: Results text vs Table 1")
cnt = Counter(r["Country"] for r in rows)
TEXT = {"Nigeria": 8, "Kenya": 6, "Ghana": 5, "Ethiopia": 5, "Uganda": 4}   # "Nigeria (eight studies), Kenya (six), ..."
for c, t in TEXT.items():
    print(f"   {c:10s} text {t}  table {cnt[c]}")
print(f"   distinct countries: text '21 SSA countries', table {len(cnt)} ({', '.join(sorted(cnt))})")
print(f"   Malawi (named in the Results text): {cnt['Malawi']} rows in the table")

head("Diagnostic methods: Results text vs Table 1")
meth = [r["Diagnostic method"] for r in rows]
widal = sum("Widal" in m for m in meth)
blood = sum("Blood culture" in m for m in meth)
pcr = sum("PCR" in m for m in meth)
typhi = sum("Typhidot" in m for m in meth)
print(f"   Widal test:    text 'reported in 32 studies' (abstract 'approximately 75%'); table {widal} rows ({100 * widal / n:.1f}%)")
print(f"   Blood culture: text 'used in 28 of the 40 studies'; table {blood} rows")
print(f"   PCR:           text 'in five studies'; table {pcr} rows")
print(f"   Typhidot:      text 'in seven studies'; table {typhi} rows")
print(f"   method counts: {dict(Counter(meth).most_common())}")

head("Prevalence ranges: text vs Table 1")
print(f"   total: text 'ranging from 1.5% to 15.0%'; table {min(to)}-{max(to)}")
print(f"   children: text 'ranging from 5.5% to 16.5%'; table {min(ch)}-{max(ch)}")
eth = [float(r[TO]) for r in rows if r["Country"] == "Ethiopia"]
print(f"   Ethiopia: text 'highest reported prevalence ... exceeding 12%'; table Ethiopia totals {sorted(eth)}")

head("Subgroup comparisons: text vs Table 1")
c_high = sum(c > m and c > f for c, m, f in zip(ch, ma, fe))
f_high = sum(f > m for m, f in zip(ma, fe))
print(f"   children above both adult groups: text 'reported in 85% of the studies'; table {c_high} of {n} ({100 * c_high / n:.0f}%)")
print(f"   adult females above males: text 'In most studies (80%)'; table {f_high} of {n} ({100 * f_high / n:.0f}%)")

head("Sample sizes and years: text vs Table 1")
ss = [int(r["Sample size"]) for r in rows]
yr = [int(r["Year"]) for r in rows]
print(f"   sample size: text 'ranging from 150 to 1498 ... median of approximately 790'; "
      f"table {min(ss)}-{max(ss)}, median {statistics.median(ss)}")
print(f"   years: text 'published between 2000 and 2024'; table {min(yr)}-{max(yr)}")

head("Each subgroup prevalence lies within 0.8-1.2 times the total")
ratios = [x / t for col in (ch, ma, fe) for x, t in zip(col, to)]
inside = sum(0.8 - 0.005 / t <= x / t <= 1.2 + 0.005 / t for col in (ch, ma, fe) for x, t in zip(col, to))
print(f"   ratio subgroup / total: min {min(ratios):.4f}, max {max(ratios):.4f}; "
      f"{inside} of {len(ratios)} within [0.8, 1.2] after allowing for 2-decimal rounding")
outside = sum(not (min(c, m, f) <= t <= max(c, m, f)) for c, m, f, t in zip(ch, ma, fe, to))
print(f"   rows whose total lies outside the range of its three subgroup values: {outside} of {n}")

head("Table 1 studies vs the article's reference list")
REFS = [  # (number, year, author surnames) from the article's reference list
    (1, 2019, ['El-Radhi', 'El-Radhi']), (2, 2010, ['Baker', 'Favorov', 'Dougan']), (3, 2006, ['Bhutta']),
    (4, 2017, ['Marks', 'von Kalckreuth', 'Aaby', 'Adu-Sarkodie', 'El Tayeb', 'Ali']),
    (5, 2021, ['World Health Organization']), (6, 2015, ['Crump', 'Sjölund-Karlsson', 'Gordon', 'Parry']),
    (7, 2017, ['Uche', 'MacLennan', 'Saul']),
    (8, 2023, ['Crump', 'Nyirenda', 'Kalonji', 'Phoba', 'Tack', 'Platts-Mills', 'Gordon']),
    (9, 2016, ['Von Kalckreuth', 'Konings', 'Aaby', 'Adu-Sarkodie', 'Ali', 'Aseffa', 'Baker']),
    (10, 2019, ['Arora', 'Thorlund', 'Brenner', 'Andrews']), (11, 2022, ['Fabre', 'Carroll', 'Cosgrove']),
    (12, 2016, ['Mogasale', 'Ramani', 'Mogasale', 'Park']),
    (13, 2016, ['Keddy', 'Sooka', 'Smith', 'Musekiwa', 'Tau', 'Klugman', 'Angulo']),
    (14, 2018, ['Klemm', 'Shakoor', 'Page', 'Qamar', 'Judge', 'Saeed']), (15, 2024, ['Alara', 'Alara']),
    (16, 2019, ['Okomo', 'Akpalu', 'Le Doare', 'Roca', 'Cousens', 'Jarde', 'Sharland']),
    (17, 2021, ['Saha', 'Tabassum', 'Saha']), (18, 2010, ['Crump', 'Mintz']),
    (19, 2024, ['Wang', 'Zhang', 'Zhao', 'Ma']),
    (20, 2022, ['Aiemjoy', 'Seidman', 'Saha', 'Munira', 'Islam Sajib', 'Sium']),
    (21, 2019, ['World Health Organization']),
    (22, 2021, ['Najib', 'Mustaffa', 'Ong', 'Selvam', 'Khalid', 'Awang', 'Zambry']),
    (23, 2019, ['Jacobs', 'Hardy', 'Semret', 'Lunguya', 'Phe', 'Affolabi', 'Yansouni']),
    (24, 2023, ['Yamin', 'Uskoković', 'Wakil', 'Goni', 'Shamsuddin', 'Mustafa', 'Alfouzan']),
    (25, 2022, ['Keddy', 'Saha', 'Kariuki', 'Kalule', 'Qamar', 'Haq', 'Okeke']),
    (26, 2024, ['Ndima Etouke', 'Ful Kuh', 'Djoumsie Gomseu', 'Nzesseu', 'Tamokou', 'Dzoyem']),
    (27, 2024, ['Hamdulay', 'Rawekar', 'Tayade', 'Kumar', 'Acharya']),
    (28, 2025, ['Osman', 'Ndombi', 'Gitahi', 'Njuguna', 'Phiri', 'Mekasha', 'Cunliffe']),
    (29, 2021, ['Bishoge']), (30, 2021, ['Kabia', 'Goodman', 'Balabanova', 'Muraya', 'Molyneux', 'Barasa']),
]
names = [r["Author(s)"].replace(" et al.", "").strip() for r in rows]
first = sum(any(nm == a[0] and int(r["Year"]) == y for _, y, a in REFS) for nm, r in zip(names, rows))
anyau = [(nm, r["Year"], num, y) for nm, r in zip(names, rows) for num, y, a in REFS if nm in a]
print(f"   Table 1 rows whose author is the first author of a reference with the same year: {first} of {n}")
print(f"   Table 1 surnames found anywhere in the reference list: "
      + ("; ".join(f"{nm} ({yy}) in ref {num} ({y})" for nm, yy, num, y in anyau) or "none"))
print(f"   distinct Table 1 authors: {len(set(names))} of {n}")
