# Reproducing data in "Epidemiologic trends, diagnostic limitations, and public health challenges of enteric fever in sub-Saharan Africa: A narrative review" with a random number generator

## Summary

- **Every numeric and categorical cell of Table 1 is reproduced: 351 of 351** (39 printed rows ×
  9 columns: year, country, sample size, key findings, diagnostic method, and the four
  prevalence columns). Only the Author(s) column is not reproduced.
- The recipe is a short Python program seeded with 42: NumPy draws the years, the total
  prevalence and the sample sizes; Python's `random` module picks the country, key finding and
  diagnostic method, then sets each subgroup prevalence to the rounded total times
  `uniform(0.8, 1.2)`.
- The program draws 40 rows. The printed table is generated rows 1–39. Generated row 0 is
  missing, which matches the caption's "n = 40" against 39 printed rows.
- The paper presents Table 1 as the 40 studies included in its literature review, extracted by
  two co-authors. It does not say any values were simulated.
- None of the 39 author–year entries in Table 1 is the first author and year of any of the
  article's 30 references. The Results text also disagrees with the table on country counts,
  diagnostic-method counts and subgroup patterns.

## Paper

Emmanuel Kwaku Ofori, Isaac Lawer Kpabitey, Nathaniel Ebo Aidoo, Seth Kwabena Amponsah.
"Epidemiologic trends, diagnostic limitations, and public health challenges of enteric fever in
sub-Saharan Africa: A narrative review." *IJID Regions* 19 (2026) 100898.
[doi:10.1016/j.ijregi.2026.100898](https://doi.org/10.1016/j.ijregi.2026.100898) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13146548).

## Table

Table 1 is captioned "Characteristics of included studies (n = 40) reporting enteric fever in
sub-Saharan Africa." It prints 39 rows, each an "Author et al." study with year, country, sample
size, a key finding, the diagnostic method, and prevalence in children, adult males, adult
females and in total. `table1.csv` transcribes it from the article XML. The PDF prints the same
values.

What the paper says about it:
- Results: "A summary of the included studies is presented in Table 1."
- Methods (Data extraction): "Two co-authors independently extracted data from the 40 included
  articles to ensure consistency and reduce the risk of human error." The variables listed
  include "reported prevalence or incidence of enteric fever".
- Methods: "Tables presented quantitative data, whereas qualitative insights were incorporated to
  provide context to findings across various settings."
- Results: "Epidemiologic data revealed prevalence rates ranging from 1.5% to 15.0%."
- Author contributions: "Isaac Lawer Kpablitey acquired the data and analyzed it under the
  supervision of Emmanuel Kwaku Ofori and Seth Kwabena Amponsah."

The article has no data availability statement. A search of its text for simulated, random,
synthetic, seed, hypothetical, illustrative and example values found no disclosure.

## Finding

```python
import numpy as np, random
np.random.seed(42); random.seed(42)
N = 40
year   = np.random.randint(2000, 2025, N)
total  = np.random.uniform(1.5, 15, N)                 # "Total prevalence rate (%)"
sample = np.random.randint(150, 1500, N)
country = random.choices(COUNTRIES, k=N)               # 12 countries
finding = random.choices(FINDINGS, k=N)                # 7 phrases
method  = random.choices(METHODS, k=N)                 # 7 methods
for i in range(N):
    t = round(total[i], 2)
    children, males, females = (round(t * random.uniform(0.8, 1.2), 2) for _ in range(3))
# Table 1 prints rows 1-39
```

The three lists, in the order that reproduces the table, are in `replay.py`. The country list is
Nigeria, Ghana, Kenya, Uganda, Tanzania, DR Congo, Ethiopia, Senegal, Zambia, Zimbabwe,
Cameroon, Mozambique.

- **Total prevalence rate**: uniform on [1.5, 15), printed to 2 decimals with trailing zeros
  dropped (9.7 for 9.70, 4 for 4.00). The bounds are the "1.5% to 15.0%" range quoted in the
  Results. The printed values run from 1.96 to 14.59.
- **Year**: integers 2000–2024, matching the abstract's "published between 2000 and 2024".
- **Sample size**: integers from 150. Any upper bound from 1392 to 1517 gives the same 39
  values; `replay.py` uses 1500. The Results say "ranging from 150 to 1498".
- **Country, key findings, diagnostic method**: equal-probability picks from lists of 12, 7 and
  7 items. Every list item appears in the table.
- **Subgroup prevalences** (children, adult males, adult females) are derived: the total,
  rounded to 2 decimals, times a fresh `uniform(0.8, 1.2)`, rounded again. They use the rounded
  total; with the unrounded total only 87 of the 117 cells reproduce.
- **The missing row.** The draws are row-aligned from generated row 0, but the table starts at
  generated row 1. Row 0 would have been 2006, Senegal, 670, "Over-reliance on Widal test
  noted", Typhidot, 2.35 / 2.16 / 2.37, total 2.13.
- The paper does not say that any value in Table 1 was simulated.

Run `python replay.py`. It regenerates every cell, writes `compare.csv` and exits non-zero on
any mismatch. It ends with:

    351 of 351 published cells reproduced exactly (39 rows x 9 columns; Author(s) not reproduced).

## Published vs generated values

Generated values are rounded to 2 decimals as printed; `compare.csv` holds every cell with the
generator's exact output and the difference.

<table>
<tr><th rowspan="2">Row</th><th rowspan="2">Author(s), year, country</th><th colspan="2">Sample size</th><th colspan="2">Children (%)</th><th colspan="2">Adult males (%)</th><th colspan="2">Adult females (%)</th><th colspan="2">Total (%)</th></tr>
<tr><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th></tr>
<tr><td>1</td><td>Mensah et al. 2019, Nigeria</td><td>1302</td><td>1302</td><td>9.82</td><td>9.82</td><td>7.76</td><td>7.76</td><td>9.02</td><td>9.02</td><td>9.7</td><td>9.70</td></tr>
<tr><td>2</td><td>Kamau et al. 2014, Uganda</td><td>797</td><td>797</td><td>3.07</td><td>3.07</td><td>4.45</td><td>4.45</td><td>4.38</td><td>4.38</td><td>3.8</td><td>3.80</td></tr>
<tr><td>3</td><td>Obeng et al. 2010, Kenya</td><td>1236</td><td>1236</td><td>2.7</td><td>2.70</td><td>2.2</td><td>2.20</td><td>1.96</td><td>1.96</td><td>2.38</td><td>2.38</td></tr>
<tr><td>4</td><td>Adeyemi et al. 2007, Zambia</td><td>1312</td><td>1312</td><td>16.47</td><td>16.47</td><td>16.87</td><td>16.87</td><td>11.94</td><td>11.94</td><td>14.31</td><td>14.31</td></tr>
<tr><td>5</td><td>Mwangi et al. 2020, Zambia</td><td>742</td><td>742</td><td>14.46</td><td>14.46</td><td>12.03</td><td>12.03</td><td>16.06</td><td>16.06</td><td>14.54</td><td>14.54</td></tr>
<tr><td>…</td><td colspan="11">rows 6–35 in <code>compare.csv</code></td></tr>
<tr><td>36</td><td>Abiola et al. 2011, Zimbabwe</td><td>542</td><td>542</td><td>7.62</td><td>7.62</td><td>10.46</td><td>10.46</td><td>7.35</td><td>7.35</td><td>8.83</td><td>8.83</td></tr>
<tr><td>37</td><td>Getachew et al. 2022, Senegal</td><td>356</td><td>356</td><td>2.97</td><td>2.97</td><td>3.53</td><td>3.53</td><td>3.64</td><td>3.64</td><td>3.4</td><td>3.40</td></tr>
<tr><td>38</td><td>Ngugi et al. 2019, Cameroon</td><td>1188</td><td>1188</td><td>11.02</td><td>11.02</td><td>10.46</td><td>10.46</td><td>14.25</td><td>14.25</td><td>12.33</td><td>12.33</td></tr>
<tr><td>39</td><td>Tadesse et al. 2024, Ethiopia</td><td>1041</td><td>1041</td><td>2.26</td><td>2.26</td><td>2.6</td><td>2.60</td><td>2.63</td><td>2.63</td><td>2.51</td><td>2.51</td></tr>
</table>

Year, country, key findings and diagnostic method match in all 39 rows as well (`compare.csv`).

## Supporting observations (`python checks.py`)

1. **Row count.** The caption says n = 40 and the text describes 40 included studies; the table
   prints 39 rows.
2. **Studies per country.** The Results give Nigeria eight studies, Kenya six, Ghana five,
   Ethiopia five and Uganda four. Table 1 has 4, 4, 4, 5 and 1. The text says the studies span
   "21 SSA countries"; the table has 12. Malawi, named in the Results, has no row.
3. **Diagnostic methods.** The Results say the Widal test was "reported in 32 studies" (abstract:
   "approximately 75%"), blood culture "was used in 28 of the 40 studies", PCR "in five studies"
   and Typhidot "in seven studies". Table 1 has 8, 17, 13 and 6 rows mentioning each.
4. **Prevalence ranges.** The text says children's prevalence ranged "from 5.5% to 16.5%"; the
   table's children column runs from 1.74 to 16.74. The text puts the highest prevalence in
   Ethiopia, "exceeding 12%"; Ethiopia's five totals in the table are 2.51 to 5.29.
5. **Subgroup patterns.** The text says children had higher prevalence in 85% of studies and
   adult females exceeded males in 80%. In the table, children exceed both adult groups in 13 of
   39 rows (33%) and females exceed males in 21 of 39 (54%).
6. **Sample sizes.** The text gives 150 to 1498 with a median "of approximately 790"; the table
   runs from 190 to 1391 with median 833.
7. **Subgroups vs total.** All 117 subgroup values lie within 0.8–1.2 times the printed total,
   allowing for rounding. In 7 of 39 rows the total lies outside the range of its own three
   subgroup values.
8. **References.** None of the 39 Table 1 rows matches the first author and year of any of the
   article's 30 references. The only Table 1 surname anywhere in the reference list is Ali
   (Table 1: 2001), a co-author on references 4 (2017) and 9 (2016). All 39 author names are
   distinct.

## Not explained

- **Author(s) column.** The 39 "Author et al." names are not reproduced. They may be a fixed list
  or drawn from a list we do not have. The Python `random` stream is fully used by the other
  columns (240 draws), so if the names were drawn from it, they came after the subgroup loop.
- **The order of the two generators.** NumPy and Python's `random` are separate streams, so the
  replay fixes the order within each stream but not how the two were interleaved.
- **Generated row 0.** Why the first generated row is absent from the published table is not
  known.

## Open checks

- No earlier version (preprint, thesis or conference paper) was found.
- Whether the PRISMA flowchart (Figure 1) and the percentages quoted in the abstract and Results
  correspond to any list of actual studies has not been checked beyond the comparisons above.

## Technical notes

- NumPy's legacy `RandomState(42)` uses 32-bit words 0–57 for the 40 years (rejection sampling
  with a 5-bit mask), words 58–137 for the 40 totals (two words per double, so doubles 29–68)
  and words 138–197 for the 40 sample sizes (11-bit mask). `replay.py` prints these positions.
  The screen matched the 39 printed totals at doubles 30–68.
- `random.seed(42)` seeds Python's own Mersenne Twister differently from NumPy's
  `np.random.seed(42)`. `random.choices` takes one `random()` per pick, so the three categorical
  columns use draws 0–119, and the subgroup loop takes draws 120–239, three per row in the order
  children, males, females.
- `random.uniform(0.8, 1.2)` is `0.8 + (1.2 - 0.8) * random()`; `replay.py` calls it directly.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why
  the values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does not
reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is still
unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 1, column 'Total prevalence rate (%)' | `np.random.seed(42)`, then `1.5 + 13.5 * np.random.random_sample(69)` | `rng(42)`, then `1.5 + 13.5 * rand(69, 1)` | 30–68 | 39 of 39 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the table, the generating recipe, checks, what is not explained, status |
| `table1.csv` | Table 1 as published, all 39 rows and 10 columns, with the paper's column names |
| `replay.py` | regenerates Table 1 with NumPy and Python's `random`; compares every cell; writes `compare.csv`; exits non-zero on any mismatch |
| `checks.py` | comparisons of the table with the paper's text and reference list; no generator |
| `compare.csv` | per row and column: published value, generated value (exact generator output) and diff (published − generated), written by `replay.py` |
| `requirements.txt` | `numpy` |
| `sources/` | downloaded material for local reference; not committed (see `.gitignore`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "No funding was received for this study."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
