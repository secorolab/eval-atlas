# Citation audit for existing benchmark rows

Generated 17 November 2026 by `python3 find_benchmarks.py existing`. Read-only with respect to the paper.

```
paper: 49 distinct cite keys, 51 BibTeX entries, 32 table rows
cited but missing from references.bib: none
in references.bib but never cited: ['Araujo2023', 'Thoduka2024']
every table row has a bibliography entry and an atlas entry
```

## What this means

- All 32 rows of Tables 2–3 resolve to keys present in `../references.bib`. No row has a dangling citation.
- Two bibliography entries are never cited anywhere in `main.tex` or `sections/*.tex`: `Araujo2023` and `Thoduka2024`.
  They may be leftovers or intended related work; decide before submission.
- `RoboCup@Work` is the one row whose dependability assessment is still a `\nico{Complete after verification ...}`
  placeholder. It is imported as `unassessed` in `db/entries/robocup-at-work.json`.
- Five cited bibliography entries have no DOI or `url` field: `James2020`, `Yuan2022`, `RoboCupSPL`, `DarpaSubT`
  and `MBZIRC`. The atlas uses a DOI from `benchmark_abstracts.md` for RLBench, the arXiv record for
  safe-control-gym, and the official competition pages listed in `references.bib` for the other three; adding
  these URLs to the paper's bibliography would make the citations self-contained.

Re-run `python3 find_benchmarks.py existing` after any edit to the tables or bibliography.
