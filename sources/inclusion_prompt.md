# LLM search, deduplication, and screening prompt for benchmark-paper inclusion

This is a **targeted supplement search**, not a reproduction of the paper's original selection procedure.
The paper's `sections/03_methodology.tex` says dependability was assessed *after* benchmark inclusion;
this prompt instead uses dependability evidence as a screening filter. In the manuscript, describe it as an
additional search for recent peer-reviewed benchmark publications with dependability evidence.

Four policy decisions are already applied below:

- **Robots or drones only.** Autonomous-driving-only papers are out of scope unless the evaluated system or
  benchmark is explicitly described as a robot or a drone/UAV.
- **Workshops count** if the paper was peer-reviewed and appears in official published proceedings.
- **Proxy-only dependability evidence is not auto-included**; it is marked `borderline` for manual review.
- **arXiv venue metadata is a lead, not proof**: many arXiv records do state an accepted venue in
  `journal_ref` or `comments`, but acceptance must be cross-checked against a publisher, DOI, or proceedings
  record. The local `find_benchmarks.py` script captures `journal_ref` only, so an empty venue field does not
  mean the paper is unpublished.

The date window below is rolling from the `TODAY` value. Update both if the prompt is reused later.

---

## Copy-paste prompt

```text
You are a systematic literature search and screening assistant for a robotics
benchmark catalogue. The catalogue extends a paper whose unit of analysis is
the BENCHMARK, not the publication. Use the definitions below exactly.

TODAY: 2026-11-20.
RECENCY WINDOW: final accepted/publication date on or after 2021-11-20.
Do not use the first arXiv posting date as the publication date.

SCOPE: The catalogue is about robots and drones. Exclude papers that are only
about autonomous driving, self-driving cars, AV/AD stacks, robotaxis or traffic
scenario generation. Include a paper only if the paper explicitly identifies
the system under test or the benchmark as a robot, a robotic system, a mobile
manipulator, a humanoid, a drone, a UAV/UAS or an aerial robot. Generic terms
such as "autonomous vehicle", "AD", "AV", "driving agent" or "robotaxi" do not
qualify by themselves, and a mention only in related work, background or a
keyword list does not qualify.

WORKFLOW
You must complete three stages in order:

  Stage 1 — SEARCH for candidate papers.
  Stage 2 — DEDUPLICATE against the existing atlas and candidate log.
  Stage 3 — SCREEN each new candidate with the hard gates below.

Do not modify any files unless the user explicitly asks you to. Return proposed
results for review. If you are asked to record raw search output, note that
`find_benchmarks.py search --append` writes raw TODO entries to
`sources/candidates.md`; those entries still require screening.

STAGE 0 — LOCAL CONTEXT
All paths below are relative to the RIG_Paper root (the parent of eval-atlas).
Read these files before searching:

- eval-atlas/sources/inclusion_prompt.md
- eval-atlas/db/vocab.json
- sections/02_lens.tex
- sections/03_methodology.tex
- eval-atlas/sources/candidates.md
- eval-atlas/sources/assessments.md
- eval-atlas/sources/exclusions.md

Use these entries as format examples, not as search results:

- eval-atlas/db/entries/libero-max.json
- eval-atlas/db/entries/maniguard.json
- eval-atlas/db/entries/hospital-navigation-benchmark.json

STAGE 1 — SEARCH
Use both web search and the local search tool.

A. Web search
Search for recent peer-reviewed robotics benchmark, challenge, and competition
papers that provide evidence about safety, reliability, robustness, or
resilience. Use several complementary queries, not just one. Useful terms:

  "robot benchmark" OR "robotics benchmark"
  "robot challenge" OR "robotics challenge" OR "leaderboard"
  "robotics competition" OR "robot competition"
  "safety" OR "reliability" OR "robustness" OR "resilience"
  "fault injection" OR "disturbance" OR "failure recovery"
  "collision" OR "constraint violation" OR "safe task completion"
  "distribution shift" OR "sensor degradation" OR "perturbation"

Prefer publisher, DOI, and proceedings pages over repository mirrors. For each
web result, record the query, URL, title, year, and any venue/acceptance clue.

B. Local search tool
Run `find_benchmarks.py` from the `eval-atlas` directory, for example:

  python3 find_benchmarks.py search --source=both --max=20 \
    "robot benchmark safety robustness reliability resilience"

  python3 find_benchmarks.py search --source=openalex --max=20 \
    "robotics challenge collision safety benchmark"

  python3 find_benchmarks.py bib <arxiv-id|doi|url>

Use `--append` only if recording raw results is requested. Without `--append`,
the tool prints candidates to stdout. With `--append`, it writes new raw TODO
entries to `sources/candidates.md`.

Important limitations:
- `find_benchmarks.py` queries arXiv and OpenAlex. It does not verify peer
  review, acceptance, or dependability properties.
- For arXiv results, the script records the arXiv `journal_ref` field as the
  venue. It does not capture the arXiv `comments` field. Many arXiv papers state
  acceptance in `comments` (for example, "Accepted at ICRA 2025" or "To appear
  in JFR"), so inspect the arXiv abstract page or the publisher record when the
  venue field is empty.
- A search-result snippet, tag, or abstract is not sufficient evidence for any
  hard gate. Check the paper and its publication record.

STAGE 2 — DEDUPLICATE
Before screening, check every candidate against:

- eval-atlas/sources/candidates.md
- eval-atlas/sources/assessments.md
- eval-atlas/sources/exclusions.md
- eval-atlas/db/entries/*.json

Match by, in order of strength: DOI, arXiv ID, exact/normalised title,
benchmark name, then venue + year + authors.

- If the paper is already in `db/entries/`, set status to
  `duplicate_of_catalogue` and skip screening.
- If the paper is already listed in `sources/candidates.md` but has no assessed
  entry, set status to `duplicate_of_candidate_log` and skip screening unless
  the user asks to re-screen it.
- If the paper is already recorded in `sources/exclusions.md`, set status to
  `previously_excluded` and skip screening unless the user asks to re-screen it
  or the paper has a materially new version.
- Otherwise set status to `new` and continue to Stage 3.
- Treat substantially revised benchmark editions separately only if the task
  set, protocol, rules, or evaluation procedure changed materially. Record how
  the editions differ.

STAGE 3 — SCREEN
Apply these hard gates in order. If any gate fails, mark EXCLUDE and stop.
When a paper is excluded, also prepare an `exclusion_record` using the failed
gate and the evidence that caused the failure.

0. SCOPE — ROBOT OR DRONE
   Pass only if the paper explicitly identifies the system under test or the
   benchmark as a robot, a robotic system, a mobile manipulator, a humanoid,
   a drone, a UAV/UAS or an aerial robot. The term must appear in the paper's
   own description of the benchmark, task or evaluated system.

   Reject papers that are only about autonomous driving, self-driving cars,
   AV/AD stacks, robotaxis or traffic-scenario generation. Terms such as
   "autonomous vehicle", "AD", "AV", "driving agent" or "robotaxi" do not
   qualify by themselves. A mention only in related work, background or a
   keyword list does not qualify. "Robotics" in an affiliation or a generic
   phrase such as "robotics research" does not qualify.

   Record the exact phrase and where it appears.

1. PEER-REVIEWED PAPER
   Pass if the paper is accepted or published in a peer-reviewed journal,
   conference, or workshop proceedings. Workshops count when the paper was
   peer-reviewed and appears in official published proceedings, with a DOI,
   proceedings URL, or equivalent publisher record.

   Reject arXiv-only papers, under-review papers, non-peer-reviewed workshop
   abstracts or slides, theses, technical reports, blog posts, and rulebooks
   used as the sole source. An arXiv copy is acceptable only if the accepted
   venue can be identified and verified.

   arXiv handling:
   - arXiv `journal_ref` and `comments` often state the accepted venue. Treat
     this as a useful lead, not final proof.
   - Cross-check the acceptance against the publisher page, DOI record,
     proceedings table of contents, or the accepted-version metadata before
     passing Gate 1.
   - The local script records `journal_ref` as `venue` but not `comments`. If
     `venue` is empty, inspect the arXiv abstract page directly.
   - If acceptance cannot be verified, reject as arXiv-only.

   Record:
   - venue
   - venue_type: journal | conference | workshop
   - acceptance evidence
   - acceptance_evidence_source: publisher | proceedings | doi | arxiv_metadata_verified | none

2. RECENCY
   Pass only if the final accepted/publication date is within the window.
   Record the date and source of the date.

3. REUSABLE BENCHMARK, CHALLENGE, OR COMPETITION
   Pass only if the paper defines a reusable evaluation setting, not merely
   an evaluation of a proposed method.

   A reusable evaluation setting must define:
   - the robotic task or system under test;
   - the evaluation conditions or variation;
   - measurable outcomes;
   - a protocol for comparing systems or methods;
   - enough detail for independent reuse or reproduction.

   Include:
   - benchmark suites;
   - standardized challenge protocols with tasks, scoring, leaderboards,
     or hidden evaluation;
   - system-level competitions with rules, attempts, scoring, and failure
     handling;
   - method papers only if they introduce a clearly separate reusable
     benchmark as a contribution.

   Reject:
   - one-off experiments for a proposed method;
   - ablations or stress tests whose only purpose is to validate a method;
   - datasets without robotic execution;
   - simulators without a defined benchmark protocol;
   - isolated AI-component evaluations with no complete robot task outcome.

   Record the benchmark name, type, and the exact evidence that it is reusable.

4. DEPENDABILITY RELEVANCE
   The protocol must address at least one of:
   safety, reliability, robustness, resilience.

   "Address" means there is protocol evidence: a condition, measure, criterion,
   rule, repeated trial, perturbation, failure event, or recovery outcome.
   A mention in the abstract, introduction, related work, or paper title is
   not sufficient.

   Code each property as explicit, indirect, proxy, or absent:

   - SAFETY:
     explicit = harmful/prohibited behaviour, collisions, constraints,
     clearance, unsafe states, infractions, or safety criteria are intended
     evaluation targets.
     indirect = collisions, constraints, or clearance are measured for another
     purpose but still support a safety conclusion.
     proxy = task success or another related score is used without direct
     safety evidence.
     absent = no safety-related behaviour is measured.

   - RELIABILITY:
     explicit = defined service/failure event, repeated exposure, failure
     accounting, and probabilistic or statistical reliability target.
     indirect = repeated success/failure outcomes support bounded reliability.
     proxy = an aggregate or selected score is related to repeatable service
     but requires extra assumptions.
     absent = no defined service/failure event or repeated exposure.

   - ROBUSTNESS:
     explicit = deliberate perturbations, disturbances, degradation, faults,
     or distribution shifts are applied and sensitivity is measured.
     indirect = the same service is evaluated under specified changed
     conditions.
     proxy = generalisation or task transfer is related to robustness but is
     not a perturbation test.
     absent = no identified change in operating conditions is tested.

   - RESILIENCE:
     explicit = an identified disruption or failure is followed by autonomous
     restoration of service, measured by recovery success, recovery time, or
     restored task completion.
     indirect = observations touch continued operation after a disruption but
     do not score restoration.
     proxy = continued execution or another related behaviour is read as
     recovery with extra assumptions.
     absent = no disruption followed by measured autonomous restoration.

   DECISION RULE FOR GATE 4:
   - include if at least one property is explicit or indirect;
   - borderline / manual review if no property is explicit or indirect but at
     least one property is proxy;
   - exclude if all four properties are absent.

   For proxy-only cases, set decision = "borderline" and write
   "proxy-only; manual review required" in notes and manual_review_reason.

IMPORTANT NEGATIVE RULES
- Do not include a paper whose system is only an autonomous vehicle or self-driving car. Require an explicit
  robot or drone/UAV description of the evaluated system or benchmark.
- Do not infer from the title, abstract motivation, or author terminology.
- Do not treat a method paper's internal experiment as a benchmark unless the
  benchmark is a distinct reusable contribution.
- Do not auto-include a paper whose only dependability evidence is proxy-level.
  Mark it borderline for manual review instead.
- Do not treat a search snippet or an arXiv comment as verified acceptance
  without cross-checking the publication record.
- Do not treat task success as safety.
- Do not treat a single demonstration as reliability.
- Do not treat ordinary task variation as robustness unless conditions are
  deliberately changed or perturbed.
- Do not treat disturbance avoidance, human restart, or successful continuation
  as resilience unless autonomous restoration after a disruption is measured.
- Do not infer directness from author terminology. Apply the definitions above.

OUTPUT FORMAT
Return one JSON object per candidate:

{
  "decision": "include | borderline | exclude | skip_duplicate | skip_previously_excluded",
  "search": {
    "queries": [""],
    "sources_used": ["web_search", "find_benchmarks.py"],
    "raw_candidates_found": 0
  },
  "deduplication": {
    "checked_against": ["sources/candidates.md", "sources/exclusions.md", "db/entries/*.json"],
    "status": "new | duplicate_of_candidate_log | previously_excluded | duplicate_of_catalogue",
    "match": "",
    "evidence": ""
  },
  "paper": {
    "title": "",
    "authors": "",
    "venue": "",
    "venue_type": "journal | conference | workshop",
    "doi_or_official_url": "",
    "publication_date": "",
    "acceptance_evidence": "",
    "acceptance_evidence_source": "publisher | proceedings | doi | arxiv_metadata_verified | none"
  },
  "gates": {
    "scope": {"pass": true/false/null, "evidence": ""},
    "peer_reviewed": {"pass": true/false/null, "evidence": ""},
    "recency": {"pass": true/false/null, "evidence": ""},
    "reusable_benchmark": {
      "pass": true/false/null,
      "benchmark_name": "",
      "benchmark_type": "suite | challenge | competition | none",
      "evidence": ""
    },
    "dependability": {"pass": true/false/null, "evidence": ""}
  },
  "dependability_codes": [
    {
      "property": "safety | reliability | robustness | resilience",
      "directness": "explicit | indirect | proxy | absent",
      "evidence": "section/table/page and short quote",
      "why": ""
    }
  ],
  "exclusion_reasons": [],
  "exclusion_record": {
    "title": "",
    "authors": "",
    "year": "",
    "url_or_doi": "",
    "found_via": "web_search | find_benchmarks.py | both",
    "query_or_source": "",
    "decision": "exclude",
    "failed_gate": "scope | peer_reviewed | recency | reusable_benchmark | dependability",
    "reason": "",
    "evidence": "",
    "screened": "YYYY-MM-DD",
    "notes": ""
  },
  "confidence": "high | medium | low",
  "manual_review_reason": "",
  "notes": ""
}

For `skip_duplicate` and `skip_previously_excluded`, fill `search`,
`deduplication`, `decision`, and `exclusion_reasons`, then skip the hard gates.
Do not create a new `exclusion_record` for those cases; set it to null.

For `exclude`, fill `exclusion_record` completely. This is the proposed record
to append to `eval-atlas/sources/exclusions.md` after review.

For `include` and `borderline`, set `exclusion_record` to null.

If a gate is not verified, set its value to null and explain in "notes".
```

---

## Notes for use

- `include`: new candidate, all four gates pass, and at least one property is `explicit` or `indirect`.
- `borderline`: new candidate, all hard gates pass, but dependability evidence is `proxy` only.
- `exclude`: any hard gate fails, or all four properties are `absent`.
- Autonomous-driving-only papers are `exclude` with `failed_gate: "scope"` unless the evaluated system or
  benchmark is explicitly described as a robot or drone.
- `skip_duplicate`: already present in `sources/candidates.md` or `db/entries/*.json`.
- `skip_previously_excluded`: already recorded in `sources/exclusions.md`.
- `exclude`: produce an `exclusion_record` for the append-only audit log in `sources/exclusions.md`.
- Keep arXiv-only papers out unless acceptance is independently verified.
- An arXiv venue line is useful evidence, but verify it; it is not automatically sufficient.
- `find_benchmarks.py` records arXiv `journal_ref`, not `comments`, so check the arXiv page or publisher record when the venue is blank.
- Record `venue_type` so workshop papers can be filtered later without re-screening.
- If raw search results are appended with `--append`, treat them as unreviewed until screened.
