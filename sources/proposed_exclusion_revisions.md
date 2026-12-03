# Proposed exclusion revisions for review

Prepared 2026-12-03. This is a review-only proposal: it does **not** change the screening JSON, exclusion log, catalogue, or website. It reconsiders existing exclusions only; no new paper search was performed.

## Proposed changes: `exclude` → `include`

These papers appear to satisfy the current robot/drone scope, recency cutoff, reusable-benchmark requirement, and dependability requirement after correcting or completing their publication/acceptance evidence.

### 1. The RoboSense Challenge: Sense Anything, Navigate Anywhere, Adapt Across Platforms

- **Current exclusion:** `peer_reviewed` — acceptance of the exact challenge report was not verified.
- **Proposed venue:** Official IROS 2025 RoboSense Challenge report, held with the 38th IEEE/RSJ International Conference on Intelligent Robots and Systems.
- **Why promote:** The official report describes a large reusable challenge with five tracks, standardized datasets, baseline models, unified evaluation protocols, hidden-test evaluation, and 143 teams from 85 institutions across 16 countries. The tracks include social navigation, cross-modal drone navigation, and cross-platform 3D perception, so the robot/drone scope is explicit; the challenge directly evaluates robustness under sensor noise, domain shift, sensor failure, and platform changes.
- **Evidence:** [arXiv HTML](https://arxiv.org/html/2601.05014); [official challenge toolkit](https://robosense2025.github.io); [IROS 2025](https://www.iros2025.org/).
- **Review note:** Confirm the final official proceedings record or accepted-challenge publication metadata before changing the decision.

### 2. Barkour: Benchmarking Animal-level Agility with Quadruped Robots

- **Current exclusion:** `peer_reviewed` — no accepted or published peer-reviewed venue was verified.
- **Proposed venue:** Acceptance/publication evidence still needs confirmation; the benchmark itself is otherwise a strong inclusion candidate.
- **Why promote if acceptance is confirmed:** Barkour is a named, reusable quadruped-robot benchmark with a physical obstacle course, time-based scoring, diverse locomotion skills, repeated trials, and explicit failure/recovery behavior. It is a prominent and commonly referenced quadruped benchmark, with a public benchmark site and substantial community visibility; the paper reports robot deployment and robustness/recovery measurements rather than only a method experiment.
- **Evidence:** [arXiv](https://arxiv.org/abs/2305.14654); [Google Research benchmark page](https://research.google/blog/barkour-benchmarking-animal-level-agility-with-quadruped-robots); [benchmark site](https://sites.google.com/view/barkour).
- **Review note:** Keep excluded unless a peer-reviewed venue or accepted proceedings record is found; popularity alone does not pass Gate 1.

### 3. RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies

- **Current exclusion:** Not currently present in the 59-paper peer-review follow-up; it is an existing peer-review exclusion.
- **Proposed venue:** Acceptance/publication evidence still needs confirmation.
- **Why promote if acceptance is confirmed:** RoboDojo is a named sim-and-real manipulation benchmark with a public website, codebase, documentation, and leaderboard. It evaluates generalist robot policies across reusable tasks and physical execution, making it substantially different from a one-off method evaluation; its 2026 release date is within the cutoff.
- **Evidence:** [arXiv](https://arxiv.org/abs/2607.04434); [benchmark website](https://robodojo-benchmark.com/); [GitHub](https://github.com/RoboDojo-Benchmark/RoboDojo).
- **Review note:** Do not promote solely on the basis of the website or leaderboard; verify an accepted venue first.

### 4. RoboSense-related IROS 2025 challenge records

- **Current exclusion:** Several RoboSense records were treated as unverified challenge papers or reports.
- **Proposed change:** Reconcile all exact-title RoboSense challenge/report records to the official IROS 2025 challenge publication, rather than treating arXiv absence of venue metadata as evidence of non-peer-review.
- **Why promote:** The official challenge page and report establish that the benchmark was run as an IROS 2025 challenge with standardized tracks and scoring. Team solution papers should still be kept separate and should not be promoted automatically unless they independently define a reusable benchmark contribution.
- **Review note:** This is a record-reconciliation proposal, not a proposal to include every participating team paper.

### 5. How Long Until Your Robot Ignores You? A Safety Benchmark for LLM Orchestrators in Human-Humanoid Collaboration

- **Current exclusion:** `peer_reviewed` — acceptance was not verified beyond arXiv metadata.
- **Proposed venue:** IEEE CBS 2026, based on the official conference program/acceptance listing.
- **Why promote if the program listing is accepted as sufficient:** The paper is explicitly a safety benchmark for humanoid collaboration and is within the recency window. The benchmark targets human-humanoid interaction safety and orchestrator behavior, which is within scope and directly dependability-relevant.
- **Evidence:** [arXiv](https://arxiv.org/abs/2609.07288); [IEEE CBS 2026 program](https://ras.papercept.net/conferences/conferences/CBS26/program/CBS26_ContentListWeb_3.html); [CBS 2026](https://attend.ieee.org/cbs-2026).
- **Review note:** The benchmark gate should be checked separately: the original screening record marked the reusable-benchmark gate as unverified/failed. Acceptance alone is not enough if the paper does not define a reusable protocol.

## Previously promoted records that should remain included

These eight records were already promoted to the website after the IEEE Xplore/publication follow-up and should remain included pending review:

1. **Toward Active Object Detection for UAVs in the Wild** — IEEE TPAMI, DOI [10.1109/TPAMI.2026.3757554](https://doi.org/10.1109/TPAMI.2026.3757554).
2. **ARCGym** — IEEE Robotics and Automation Letters, DOI [10.1109/LRA.2026.3734868](https://doi.org/10.1109/LRA.2026.3734868).
3. **Human-Robot collaboration in surgery** — IEEE RO-MAN 2025, IEEE Xplore document [11217781](https://ieeexplore.ieee.org/document/11217781).
4. **Robo2Process / RoboProcessBench** — NeurIPS 2026 Evaluations & Datasets poster [record](https://neurips.cc/virtual/2026/poster/139684).
5. **SatNav** — NeurIPS 2026 Evaluations & Datasets poster; [project page](https://eku127.github.io/SatNav/).
6. **RoboWM-Bench** — CVPR 2026 Workshops; [CVF proceedings page](https://openaccess.thecvf.com/content/CVPR2026W/GigaBrainChallenge/html/Jiang_RoboWM-Bench_A_Benchmark_for_Evaluating_World_Models_in_Robotic_Manipulation_CVPRW_2026_paper.html).
7. **MyoChallenge 2025** — NeurIPS 2026 Evaluations & Datasets poster [record](https://neurips.cc/virtual/2026/poster/138899).
8. **Is your VLM Sky-Ready?** — CVPR 2026; [CVF proceedings page](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Is_your_VLM_Sky-Ready_A_Comprehensive_Spatial_Intelligence_Benchmark_for_UAV_Navigation_CVPR_2026_paper.html).

## Popular or important exclusions that should **not** be promoted under the current cutoff

These are important benchmarks, but they fail the current rolling publication-date cutoff or another hard gate. They should be retained as exclusions unless the cutoff policy changes.

| Paper                                                                    | Why it is important                                                           | Why it remains excluded                                                                                               |
| ------------------------------------------------------------------------ | ----------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| OCRTOC                                                                   | IEEE RA-L cloud grasping/manipulation competition; widely used and cited      | Official publication date is 2021-11-18, two days before the 2021-11-20 cutoff                                        |
| ROBEL                                                                    | CoRL 2019 low-cost robot benchmark; highly cited and widely reused            | Publication is outside the cutoff                                                                                     |
| RobotSlang                                                               | CoRL 2020 dialog-guided robot localization/navigation benchmark; widely cited | Publication is outside the cutoff                                                                                     |
| Benchmarking Tether-based UAV Motion Primitives                          | IEEE SSRR 2019                                                                | Publication is outside the cutoff                                                                                     |
| Benchmarking Simulated Robotic Manipulation through a Real World Dataset | IEEE RA-L 2020                                                                | Publication is outside the cutoff                                                                                     |
| Assessing the Search and Rescue Domain                                   | IEEE ICCC 2016                                                                | Publication is outside the cutoff                                                                                     |
| A Benchmarking of DCM Based Architectures                                | International Journal of Humanoid Robotics 2020                               | Publication is outside the cutoff and not an IEEE venue                                                               |
| Stanford Pupper                                                          | Popular low-cost quadruped platform                                           | No peer-reviewed publication verified; platform paper also does not clearly define a dependability benchmark protocol |
| CERBERUS                                                                 | DARPA SubT system and competition work                                        | Current record is a team/system report, not a distinct reusable benchmark contribution                                |

## Recent named benchmarks requiring a venue check before promotion

These are plausible high-value candidates because they have named benchmarks, public resources, leaderboards, or likely community reuse. They should receive a targeted acceptance/proceedings check before any website change:

- **SafeVLA-Bench** — active leaderboard and cited preprint, but no verified peer-reviewed venue in the current record.
- **UMI-Bench 1.0** — real-world tabletop manipulation benchmark with public dataset/checkpoints, but arXiv-only in the current record.
- **ESARBench** — UAV search-and-rescue benchmark with public implementation, but arXiv-only in the current record.
- **RoboBugBench** — real-robot software benchmark with an audited oracle, but the identified workshop was n^on-archival.
- **IMBench** — named manipulation benchmark accepted at CoRL 2026 according to the project page, but the proceedings record needs verification.
- **EMMOE** — named embodied mobile-manipulation benchmark with public resources, but the TMLR acceptance status was unresolved.
- **ContactBench 1.0**, **LADDER**, **NavVerse**, **BiDex-100**, **RoboWorld**, and **RobotValues** — named recent benchmarks, but current records lack sufficiently verified peer-reviewed publication evidence.

## Recommended review order

1. Verify the official IROS 2025 RoboSense challenge publication record.
2. Verify Barkour's peer-reviewed status.
3. Verify RoboDojo's accepted venue.
4. Verify IMBench's CoRL 2026 proceedings status.
5. Re-check the reusable-benchmark gate for the IEEE CBS humanoid-safety paper.
6. Re-check OCRTOC only if the recency cutoff is intentionally relaxed; otherwise retain it as an important historical exclusion.

The four paper-level promotions in this proposal have now been added to the website catalogue; their venue/acceptance caveats remain in the entry notes for review.
