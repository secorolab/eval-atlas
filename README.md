# RIG Benchmark Map — fork of Eval Atlas

This repository is a **fork** of [Convergent-Robotics/eval-atlas](https://github.com/Convergent-Robotics/eval-atlas),
hosted at [secorolab/eval-atlas](https://github.com/secorolab/eval-atlas). It is the dependability-benchmark
companion to the paper "What Do Robotics Benchmarks Tell Us About Dependability?" in the parent directory.

Changes are pushed only to this fork. No fetch, pull, push or any other operation against
`Convergent-Robotics/eval-atlas` is performed or intended. The paper repository itself is treated as
read-only by the tools here.

## What it does now

- Holds the 32 benchmark/challenge/competition rows of the paper's Tables 2–3 plus 149 provisional supplement
  records as one JSON file per row in
  `db/entries/`, coded for safety, reliability, robustness and resilience.
- Records the paper's five cross-cutting findings in `db/gaps/`.
- Builds a standalone page, `docs/index.html`, with a configurable coverage matrix, property matrix,
  findings, a searchable catalogue and the assessment rubric. The coverage matrix can use dependability
  properties and coverage levels as rows or columns. Catalogue dropdowns can filter by property, coverage
  level, and included, search-candidate, borderline/manual-review or excluded papers. Open the file in a
  browser; it needs no server or network.
- Provides a local literature search and citation checker for extending the paper's benchmark collection.

## Tools (Python 3 standard library only)

```
python3 import_paper_tables.py          re-import Tables 2-3; preserves a manual props/why assessment when the table cell is unassessed
python3 find_benchmarks.py existing     check paper \cite keys against references.bib and the atlas
python3 find_benchmarks.py search --source=arxiv|openalex|both --max=N --append "query words"
python3 find_benchmarks.py bib <arxiv-id|doi|url>
python3 atlas.py check                  validate every entry and finding against db/vocab.json
python3 atlas.py stats                  coverage counts supporting the findings
python3 atlas.py new <id>               create a blank search candidate
python3 atlas.py fmt                    rewrite db files in the house layout
python3 atlas.py export                 check, then embed the data in docs/index.html
```

`find_benchmarks.py` writes only to `sources/candidates.md`; `import_paper_tables.py` writes only to
`db/entries/`. Neither touches `../references.bib` or `../sections/`.

## Data model

Each entry has: `id`, `name`, `kind` (benchmark/challenge/competition/candidate),
`status` (in_paper/candidate/borderline), `url`, `cite` (BibTeX keys), `venue`, `summary`, `numbers`,
`domain`, `setting`, `fidelity`, `variation`, `measures`, `criterion`
(hard/soft/probabilistic/unspecified) and `props`. `props` maps each of
`safety`, `reliability`, `robustness`, `resilience` to `explicit`, `indirect`, `proxy`, `absent` or
`unassessed`, optionally with a scope note such as `explicit (social)`. `why` holds one-line reasons from
`../dependability_assessment_rationale.md` and `sources/assessments.md`. Labels and rubrics live in
`db/vocab.json`.

A finding in `db/gaps/` has `id`, `order`, `title`, `body`, `map` (axes to show in the coverage matrix) and
`links` (names in the body mapped to an entry id or URL).

## Current results

- `sources/citation_audit.md`: every table row has a bibliography entry; two bibliography entries are uncited.
- `sources/candidates.md`: 141 curated candidate records found by the local searches. One hundred forty-nine have
  provisional entries in `db/entries/` (140 `candidate`, 9 `borderline`) so they appear in the website catalogue,
  and all 149 have provisional dependability ratings. The `borderline` entries are proxy-only cases that appear
  under the website's **Borderline / manual review** filter. None has been added to `../references.bib` or the paper
  tables.
- `sources/assessments.md`: provisional ratings and primary-source evidence for those 149 entries and for the paper's
  RoboCup@Work row, whose paper table cell is still a verification placeholder. These assessments are local and have
  not been copied into `../sections/` or `../references.bib`.
- `sources/inclusion_prompt.md`: end-to-end search, deduplication and screening prompt for adding new candidates.
  It covers robots and drones only; autonomous-driving-only papers are excluded by the scope gate.
- `sources/exclusions.md`: audit log of searched papers that were rejected, currently 159 records after removing
  twelve records whose peer-reviewed venues or acceptance records were subsequently verified
  from the screening runs, with the failed gate and evidence for each decision.
- `sources/screening-results-2026-11-27.json`: full machine-readable result of the targeted robots/drones-only
  supplement search, including accepted, borderline, excluded, duplicate and previously excluded records. `atlas.py export` embeds these
  records in the website catalogue.

## Provenance

The upstream repository's code (`atlas.py`, `fetch_abstracts.py`, `docs/index.html`) was MIT licensed and its
data/text (`db/`, `factcheck-2026-11-03.md`, `sources/abstracts.md`) CC BY 4.0. Those files from the original
release remain in this clone for attribution; `factcheck-2026-11-03.md` and `sources/abstracts.md` document the
**old** safety-evaluation corpus and are not used by the new tools. See [`LICENSE`](LICENSE) and
[`LICENSE-DATA`](LICENSE-DATA). The upstream citation is preserved in [`CITATION.cff`](CITATION.cff).
