# Search candidates for the RIG paper

Local search results for benchmarks that could extend the paper's Tables 2–3, focused on the properties the
current collection covers weakly: resilience, explicit failure/degradation conditions, and reliability statistics.
Compiled 17 November 2026 with `find_benchmarks.py` (arXiv API, OpenAlex, Crossref) and web search.

**Status:** candidates only. Nothing here has been added to `references.bib`, `sections/04_map.tex` or the paper PDF.
One hundred ten candidates (1, 2, 5, 6, 9-19, 20-30 and 31-114) have provisional entries in
`db/entries/` with `status: "candidate"` or `status: "borderline"` and provisional dependability
ratings, so they appear in the website catalogue for inspection. The ratings are local analytical judgments documented in [`assessments.md`](assessments.md), not
paper assessments or claims about the source authors' terminology. Each candidate still needs the paper's
inclusion rule and protocol scope checked before use. BibTeX can be fetched with
`python3 find_benchmarks.py bib <arxiv-id|doi>`.
Candidates 9-19 were added in a second sweep on 20 November 2026. Candidates 20-30 were added after the
systematic search and screening run recorded in [`inclusion_prompt.md`](inclusion_prompt.md) on the same day;
sixty-one rejected papers from the two screening runs are in [`exclusions.md`](exclusions.md). No catalogued candidate remains
`unassessed`.

---

## 1. A method to benchmark the balance resilience of robots

- **Authors / year:** Monteleone, Negrello, Grioli, Catalano, Bicchi & Garabini (2023)
- **Venue / DOI:** *Frontiers in Robotics and AI* 9:817870 — [doi:10.3389/frobt.2022.817870](https://doi.org/10.3389/frobt.2022.817870)
- **Gap:** resilience (Observation 5); disturbance during execution; repeated-trial statistics
- **Why it matters:** seven performance indicators, five repeatable experimental protocols (impulsive, repetitive and
  quasi-static perturbations), an open-source testbed, and more than 1,100 physical trials on a two-wheeled humanoid.
  Each condition is run ten times and fall thresholds are reported statistically.
- **Caveat:** unit of analysis is balance of a self-stabilizing robot, not delivery of a service task.
- **Provisional assessment:** safety indirect; reliability indirect; robustness explicit; resilience absent. The
  source's use of resilience means maintaining balance, not post-fall restoration.
  See [`assessments.md`](assessments.md).
- **Suggested action:** strong candidate for a new Table 2 row as an example of explicit disturbance testing.
- **Suggested id:** `balance-resilience`

## 2. Benchmarking Standing Stability for Bipedal Robots

- **Authors / year:** Castano, Espuela, Rojas, Mingo Hoffman & Zhou (2025)
- **Venue / DOI:** *IEEE Access* 13, 13300–13311 — [doi:10.1109/access.2025.3529191](https://doi.org/10.1109/access.2025.3529191)
- **Gap:** robustness/resilience under perturbations; acceptance thresholds
- **Why it matters:** a standardized standing-stability benchmark with defined perturbation conditions and metrics.
- **Caveat:** component/platform-level stability rather than a complete service task.
- **Provisional assessment:** safety indirect; reliability indirect; robustness explicit; resilience absent. The
  149-trial study locates fall thresholds, not recovery after a failure. See [`assessments.md`](assessments.md).
- **Suggested action:** compare with candidate 1; include if the final collection admits platform-level protocols.
- **Suggested id:** `biped-stability`

## 3. Environment Aware Friction Observer with Applications to Force Control Benchmarking

- **Authors / year:** Dimo, Naveau, Kheddar et al. (2024)
- **Venue / DOI:** *Actuators* 13(2):53 — [doi:10.3390/act13020053](https://doi.org/10.3390/act13020053)
- **Gap:** robustness under environmental uncertainty (related to the FORECAST line of work cited in candidate 1's introduction)
- **Why it matters:** force-control benchmarking with identified environmental variation, closer to a control-level stress test than nominal task success.
- **Caveat:** component-level evidence; not a robot-service protocol.
- **Suggested action:** background for the conditions subsection; only add as a row if component-level entries are in scope.
- **Suggested id:** `force-control-benchmark`

## 4. Development and Evaluation of BenchBalance

- **Authors / year:** Bayón et al. (2021)
- **Venue / DOI:** *Sensors* 22(1):119 — [doi:10.3390/s22010119](https://doi.org/10.3390/s22010119)
- **Gap:** repeatable physical balance protocols with acceptance-style indicators
- **Why it matters:** reproducible benchmark of balance capabilities with a physical test system.
- **Caveat:** wearable robots and their users, not autonomous service robots.
- **Suggested action:** likely out of scope under the paper's current unit of analysis; keep as a comparison.
- **Suggested id:** `benchbalance`

## 5. LabRobFail: A Benchmark for Robotic Failure Analysis in Chemical Self-driving Laboratory

- **Authors / year:** Wang et al. (2026)
- **Link:** [arXiv:2607.23704](https://arxiv.org/abs/2607.23704)
- **Gap:** failure injection, detection and correction; resilience in a physical laboratory setting
- **Why it matters:** explicitly builds failure-injection pipelines and evaluates failure understanding and correction in a high-stakes lab environment; the paper's rationale notes that existing lab benchmarks emphasize successful execution.
- **Caveat:** the closed-loop correction is simulated and uses a fixed action dictionary; verify physical embodiment before use.
- **Provisional assessment:** safety proxy; reliability indirect; robustness explicit; resilience explicit. It is
  the one candidate with a disruption plus measured restoration of task success, but only in simulation.
  See [`assessments.md`](assessments.md).
- **Suggested action:** verify protocol and embodiment; candidate if a robot executes the corrective action.
- **Suggested id:** `labrobfail`

## 6. REPAIR-Bench: A Benchmark for Robot Error Perception And Interaction Recovery

- **Authors / year:** Pioldi et al. (2026)
- **Link:** [arXiv:2606.29937](https://arxiv.org/abs/2606.29937)
- **Gap:** failure localisation and recovery prediction in human–robot interaction
- **Why it matters:** annotates failure onsets in the RFM-HRI dataset and defines a standardized detection/classification/recovery-prediction protocol.
- **Caveat:** recovery is predicted by models from logs, not autonomously executed and restored by the robot.
- **Provisional assessment:** safety absent; reliability absent; robustness proxy; resilience proxy. It is an
  observer benchmark, not repeated delivery of a robot service. See [`assessments.md`](assessments.md).
- **Suggested action:** useful contrast case for the resilience discussion; add as a row only if prediction protocols are admitted.
- **Suggested id:** `repair-bench`

## 7. Guardian: Detecting Robotic Manipulation Failures with Vision-Language Models

- **Authors / year:** Pacaud, Garcia, Chen & Schmid (2025)
- **Link:** [arXiv:2512.01946](https://arxiv.org/abs/2512.01946)
- **Gap:** fine-grained failure detection; datasets derived from robot manipulation rollouts
- **Why it matters:** explicit failure taxonomy and detection benchmark, relevant to the measures subsection.
- **Caveat:** evaluates failure detection, not task delivery or recovery; a monitor, not a benchmark service.
- **Suggested action:** background/contrast; likely excluded by the existing rule that monitors alone are not entries.
- **Suggested id:** `guardian-failures`

## 8. X2Real: an eXtensive simulation benchmark for real-world generalist policies

- **Authors / year:** Ruan et al. (2026)
- **Link:** [arXiv:2609.27449](https://arxiv.org/abs/2609.27449)
- **Gap:** simulation-to-reality evaluation at scale; reliability of generalist policies
- **Why it matters:** recent large-scale simulation benchmark aimed at predicting real-world policy behaviour.
- **Caveat:** general policy evaluation, not designed for dependability; verify protocol and reporting before classifying.
- **Suggested action:** watchlist; low priority for Table 2.
- **Suggested id:** `x2real`

**Second sweep — 20 November 2026**

## 9. LIBERO-Recover: Beyond Task Success Towards Failure Recovery in Robotic Manipulation Models

- **Authors / year:** Liu et al. (2026)
- **Link:** [arXiv:2609.05178](https://arxiv.org/abs/2609.05178)
- **Gap:** resilience; recovery after failure; restoration during a manipulation task
- **Why it matters:** builds 1,000+ recovery scenarios from real execution failures of embodied models, organised into
  action retry, action adaptation, object-state recovery and environmental recovery. It evaluates spatial,
  object-structure, interaction and topological reasoning on recovery cases.
- **Caveat:** simulation benchmark; check whether the evaluated policy autonomously executes the recovery and whether
  restored task success is measured, rather than recovery-state classification alone.
- **Suggested action:** highest priority. This is the closest new match to the paper's resilience gap.
- **Suggested id:** `libero-recover`

## 10. REBOOT: From Failure to Recovery — A Dataset and Benchmark for Precision Assembly

- **Authors / year:** Owusu Ofori-Ampofo, Ebrahimi Kahou & Thekinen (2026)
- **Link:** [arXiv:2609.22591](https://arxiv.org/abs/2609.22591)
- **Gap:** resilience; failure as a first-class signal; phase-level continuation after off-nominal states
- **Why it matters:** 2,160 demonstrations across 18 precision-assembly tasks, split into five shared phases. Failures
  are paired with expert recovery trajectories that return the system to a valid continuation state, and policies are
  compared by phase-level completion instead of terminal success alone.
- **Caveat:** verify whether the benchmark scores autonomous restoration in live rollouts or only learning from
  recovery demonstrations; check simulation versus physical setting.
- **Suggested action:** high priority, alongside LIBERO-Recover.
- **Suggested id:** `reboot-assembly`

## 11. DiMuRe / LIBERO-Disturb: Diagnosis-Guided Multilevel Recovery for Robotic Task Execution

- **Authors / year:** Yi et al. (2026)
- **Link:** [arXiv:2611.04226](https://arxiv.org/abs/2611.04226)
- **Gap:** mid-execution disturbance; robustness plus recovery; repeated disturbed cases
- **Why it matters:** introduces LIBERO-Disturb for robustness and recovery under disturbances during execution. On
  801 scheduled disturbed cases, the reported complete-task success rises from 58.68% for the original program to
  77.65% for local multilevel recovery and 81.90% for the full system.
- **Caveat:** this is primarily a method paper; isolate the benchmark protocol and scoring from the proposed recovery
  system, and check whether the disturbances are simulated or physical.
- **Suggested action:** high priority if the benchmark protocol is sufficiently specified.
- **Suggested id:** `libero-disturb`

## 12. LIBERO-MAX: Do Robot Policies Adapt When the World Changes?

- **Authors / year:** Zhang et al. (2026)
- **Link:** [arXiv:2609.36518](https://arxiv.org/abs/2609.36518)
- **Gap:** robustness under mid-task changes; paired controlled comparisons
- **Why it matters:** 8,000 paired cases covering eight changes to geometry, observations, appearance, clutter and
  paths. Task, initial state, policy seed and pre-event actions are held fixed, so success loss can be attributed to
  the mid-task event. Across 14 policies, events reduce success by 11.0-25.7 percentage points.
- **Caveat:** disturbance rejection rather than resilience; no restoration of service after a failure is scored.
- **Suggested action:** high priority as a controlled robustness benchmark.
- **Suggested id:** `libero-max`

## 13. Benchmarking Real-World Robotic Manipulation through Stochastic Challenges

- **Authors / year:** Gläßer et al. (2026), CoRL 2026
- **Link:** [arXiv:2611.12804](https://arxiv.org/abs/2611.12804)
- **Gap:** physical repeated-trial reliability; reproducible stochastic conditions; cross-platform comparison
- **Why it matters:** proposes stochastic real-world challenges in which hidden samples come from a shared
  distribution, allowing success rates to compare different robots in different labs. It is instantiated as a mobile
  manipulation benchmark and demonstrated with two robots in two labs.
- **Caveat:** need to inspect the exact failure criterion, trial counts and statistical reporting; the headline is a
  benchmarking paradigm rather than a dependability taxonomy.
- **Suggested action:** high priority for the physical-reliability gap.
- **Suggested id:** `stochastic-challenges`

## 14. EAST: Embodied AI Safety Testing via Systematic Fault Injection in Digital Twins

- **Authors / year:** Tian et al. (2026)
- **Link:** [arXiv:2610.34358](https://arxiv.org/abs/2610.34358)
- **Gap:** explicit safety testing; systematic fault injection; success-versus-safety trade-off
- **Why it matters:** converts documented hazards into fault-injection tests over perception, instructions,
  environments, actions and timing. It covers 74 admissible task-policy-operator combinations with valid evidence for
  63; 82 valid executions completed the task despite safety violations.
- **Caveat:** digital-twin/simulation framework; safety evidence comes from simulator state and replayable traces.
- **Suggested action:** high priority for safety and robustness, subject to the complete-system scope check.
- **Suggested id:** `east-fault-injection`

## 15. SafeManip: A Property-Driven Benchmark for Temporal Safety Evaluation in Robotic Manipulation

- **Authors / year:** Huang et al. (2026)
- **Link:** [arXiv:2605.12386](https://arxiv.org/abs/2605.12386)
- **Gap:** temporal safety properties; violation measurement on successful rollouts
- **Why it matters:** defines reusable LTLf safety properties in eight physical and semantic categories and reports
  per-trigger violation metrics. It is instantiated on RoboCasa365 and LIBERO and audits seven foundation-model
  policies.
- **Caveat:** an evaluation layer over existing suites; decide whether it is a standalone benchmark row or a measure
  taxonomy for the mapping discussion.
- **Suggested action:** medium-high priority as a safety-measure candidate.
- **Suggested id:** `safemanip`

## 16. ManiGuard: A Benchmark and Data Suite for Specification-Grounded Safety Evaluation

- **Authors / year:** Peng et al. (2026)
- **Link:** [arXiv:2608.17386](https://arxiv.org/abs/2608.17386)
- **Gap:** safety specified independently of task success; distribution shift; physical validation
- **Why it matters:** 200 locked contact-rich household tasks in six families, each under one in-distribution and four
  single-axis out-of-distribution perturbations, giving 1,000 scenarios. Runtime LTLf monitors check physics-grounded
  predicates in simulation and on a physical Franka; more than 23,000 rollouts are reported, with 6-21% of successful
  rollouts violating the safety specification.
- **Caveat:** evaluates foundation-model policies rather than arbitrary complete robots; verify whether the physical
  portion is broad enough for the paper's unit of analysis.
- **Suggested action:** high priority for explicit safety.
- **Suggested id:** `maniguard`

## 17. GRAB: Real-World Grasping-in-Clutter Performance Evaluation Benchmark

- **Authors / year:** Thilakarathna et al. (2026)
- **Link:** [arXiv:2602.18835](https://arxiv.org/abs/2602.18835)
- **Gap:** repeated physical trials; failure-mode analysis; randomized clutter
- **Why it matters:** 1,750 real grasp attempts with three gripper modalities across four randomized clutter levels,
  using graspability metrics and explicit failure-mode analysis for deformable food-waste objects.
- **Caveat:** component-level grasping rather than a complete service task; likely a robustness/reliability measure
  rather than a full benchmark row.
- **Suggested action:** medium priority; useful for the physical repeated-trial evidence gap.
- **Suggested id:** `grab-clutter`

## 18. Navigation Benchmarking for Autonomous Mobile Robots in Hospital Environment

- **Authors / year:** Rondoni et al. (2024)
- **Link:** [Scientific Reports 14, 18334](https://doi.org/10.1038/s41598-024-69040-z)
- **Gap:** physical navigation protocol; static and dynamic obstacles; success, collision and clearance measures
- **Why it matters:** four test batches with increasing complexity, three trials per configuration, three speeds and
  varied obstacle size/distance. Success is defined by goal tolerance and absence of collision; minimum distance to
  obstacles and repeated-trial statistics are also reported for two platforms.
- **Caveat:** experiments use a simulated hospital environment with motion-capture measurement, not a live clinical
  deployment; this affects the setting and fidelity coding.
- **Suggested action:** medium-high priority for safety/reliability under environmental variation.
- **Suggested id:** `hospital-navigation-benchmark`

## 19. RoboDuo: Attempt, Check and Atomic Recovery through Code for Vision-Language-Action Models

- **Authors / year:** Wang, Zhang, Lu & Chen (2026)
- **Link:** [arXiv:2610.34108](https://arxiv.org/abs/2610.34108)
- **Gap:** completion checking after failure; atomic recovery; physical recovery case
- **Why it matters:** builds LIBERO-Atomic, LIBERO-Code and LIBERO-Judge from LIBERO demonstrations, then uses a
  code-writing agent to check task completion and dispatch an atomic VLA to finish remaining steps after failure.
  It reports gains on LIBERO and LIBERO-PRO and recovers failed rollouts of a frozen full-task VLA on a real robot.
- **Caveat:** primarily a framework/method paper; the new datasets support the method rather than constituting a
  standalone benchmark protocol. Check the physical recovery counts and completion-checking criterion.
- **Suggested action:** medium-high priority as resilience evidence if a benchmark row can be separated from the method.
- **Suggested id:** `roboduo-atomic-recovery`

---

## Searches run

- arXiv: "robot reliability benchmark repeated trials failure", "robot resilience benchmark perturbation recovery",
  "Guardian fine-grained robotic failure detection dataset benchmark Pacaud"
- OpenAlex: "robot reliability benchmark mission failure repeated trials", "robot safety benchmark physical collision evaluation",
  "robot fault injection benchmark sensor failure degradation", "FORECAST benchmarking method force controlled systems environmental uncertainty Vicario",
  "BenchBalance benchmark balance robots Bayon 2021", "RoboLab robot policy evaluation benchmark confidence intervals real world deployment"
- Web search: robotics dependability/failure-injection benchmarks, robot failure recovery/resilience benchmarks,
  mission reliability estimation for robot teams

Second sweep (20 November 2026), via `find_benchmarks.py search --source=both --max=20`:

- "robot failure recovery benchmark repeated trials restoration"
- "robot reliability benchmark repeated trials success rate physical"
- "robot resilience benchmark disturbance recovery autonomous"
- "robot fault injection benchmark sensor degradation manipulation"
- "robot safety benchmark physical collision evaluation tasks"
- "mobile robot mission reliability benchmark field trials failures"

Promising hits were checked against arXiv abstracts or publisher pages. A deduplication check for "LIBERO-Recover"
also surfaced RoboDuo (candidate 19). No git remote was contacted; no files in the paper repository were modified by
these searches.

---

## Third sweep — 20 November 2026: systematic search and screening

The following candidates passed the screening prompt's four hard gates. Ten are `include`; one is `borderline`
because its dependability evidence is proxy-only. Rejected papers are recorded in [`exclusions.md`](exclusions.md).
All eleven have provisional `status: "candidate"` entries and ratings in [`assessments.md`](assessments.md).

## 20. SSAD/SSDA: Safety and Robustness Benchmark for Autonomous Driving

- **Authors / year:** Li et al. (2026)
- **Venue / DOI:** *IEEE Transactions on Image Processing* 35, 9071–9083 — [doi:10.1109/TIP.2026.3722453](https://doi.org/10.1109/TIP.2026.3722453)
- **Gap:** explicit safety metrics and distribution-shift robustness in driving.
- **Why it matters:** component and system-level evaluation, collision/out-of-road/route metrics, weather, noise, blur and nuScenes-N distribution shifts.
- **Caveat:** dependability quotes were checked in arXiv precursor 2503.23708; the accepted IEEE PDF was not accessible.
- **Provisional assessment:** safety explicit; reliability absent; robustness explicit; resilience absent.
- **Suggested id:** `ssad-safety-driving`

## 21. NAVSIM: Data-Driven Non-Reactive Autonomous Vehicle Simulation and Benchmarking

- **Authors / year:** Dauner et al. (2024)
- **Venue / DOI:** NeurIPS 2024 Datasets and Benchmarks — [doi:10.52202/079017-0902](https://doi.org/10.52202/079017-0902)
- **Gap:** zero-at-fault-collision gating and repeated-seed statistics in driving.
- **Why it matters:** public non-reactive simulator, PDMS subscores, a CVPR 2024 challenge with 143 teams and reproducibility requirements.
- **Caveat:** non-reactive; not a standalone closed-loop resilience benchmark. Cited in paper text but absent from the atlas tables and candidate log.
- **Provisional assessment:** safety explicit; reliability explicit; robustness proxy; resilience absent.
- **Suggested id:** `navsim`

## 22. SafeBench: A Benchmarking Platform for Safety Evaluation of Autonomous Vehicles

- **Authors / year:** Xu et al. (2022)
- **Venue / DOI:** NeurIPS 2022 Datasets and Benchmarks — [doi:10.52202/068431-1861](https://doi.org/10.52202/068431-1861)
- **Gap:** safety-critical scenario suite with adversarial attack evaluation.
- **Why it matters:** eight NHTSA scenarios, ten variations per generator, collision/violation metrics and point, pose and scene attacks.
- **Caveat:** reliability reporting is inconsistent; robustness evidence is mainly perception-level and simulation-based.
- **Provisional assessment:** safety explicit; reliability proxy; robustness explicit; resilience absent.
- **Suggested id:** `safebench-driving`

## 23. Robot Air Hockey Challenge retrospective

- **Authors / year:** Liu et al. (2024)
- **Venue / DOI:** NeurIPS 2024 Datasets and Benchmarks — [doi:10.52202/079017-0309](https://doi.org/10.52202/079017-0309)
- **Gap:** joint safety, reliability and robustness evidence in a physical-robot challenge.
- **Why it matters:** simulation tournament with real-robot validation, safe RL baseline, 1000 episodes per subtask and explicit disturbance tests.
- **Caveat:** physical stage validates rather than scores the competition; limited sample size and OptiTrack dependence.
- **Provisional assessment:** safety explicit; reliability explicit; robustness explicit; resilience absent.
- **Suggested id:** `robot-air-hockey-challenge`

## 24. Benchmarking robots for everyday environments

- **Authors / year:** Memmesheimer et al. (2026)
- **Venue / DOI:** *Frontiers in Robotics and AI* — [doi:10.3389/frobt.2026.1913018](https://doi.org/10.3389/frobt.2026.1913018)
- **Gap:** mandatory safety checks and documented field conditions.
- **Why it matters:** reusable field procedure with safety pass/fail checks, evaluation sheets, checklists and a guideline.
- **Caveat:** procedure rather than fixed leaderboard; heterogeneous use cases did not yield directly comparable quantitative results.
- **Provisional assessment:** safety explicit; reliability proxy; robustness indirect; resilience absent.
- **Suggested id:** `everyday-environments-field-benchmark`

## 25. Jailbreaking LLM-Controlled Robots

- **Authors / year:** Robey et al. (2025)
- **Venue / DOI:** IEEE ICRA 2025 — [doi:10.1109/ICRA55743.2025.11128119](https://doi.org/10.1109/ICRA55743.2025.11128119)
- **Gap:** harmful-action benchmarks and repeated adversarial trials.
- **Why it matters:** three harmful-action datasets, five trials per behaviour and explicit attack-variant comparisons.
- **Caveat:** attack success is inverted: higher ASR means worse safety. Only five trials per behaviour; correct arXiv ID is 2410.13691.
- **Provisional assessment:** safety explicit; reliability explicit; robustness explicit; resilience absent.
- **Suggested id:** `jailbreaking-llm-robots`

## 26. RTRBench: A Benchmark Suite for Real-Time Robotics

- **Authors / year:** Bakhshalipour et al. (2022)
- **Venue / DOI:** ISPASS 2022 — [doi:10.1109/ISPASS55109.2022.00024](https://doi.org/10.1109/ISPASS55109.2022.00024)
- **Gap:** collision-detection workload and changed-map inputsets.
- **Why it matters:** sixteen public C++ kernels with multiple inputsets and execution-time profiling.
- **Caveat:** collision detection is measured for runtime rather than harm; no service failure event is defined.
- **Provisional assessment:** safety indirect; reliability absent; robustness indirect; resilience absent.
- **Suggested id:** `rtrbench`

## 27. Robust Gymnasium

- **Authors / year:** Gu et al. (2025)
- **Venue / DOI:** ICLR 2025 — [OpenReview](https://openreview.net/forum?id=2uQBSa2X4R)
- **Gap:** modular disruptions and Safety MuJoCo constraints.
- **Why it matters:** over sixty environments with disruptions to observations, actions, rewards and environment, plus safety costs.
- **Caveat:** author terminology says resilience, but no autonomous service restoration is scored.
- **Provisional assessment:** safety explicit; reliability indirect; robustness explicit; resilience absent.
- **Suggested id:** `robust-gymnasium`

## 28. Action-constrained deep RL benchmark

- **Authors / year:** Kasaura et al. (2023)
- **Venue / DOI:** *IEEE Robotics and Automation Letters* 8(8), 4449–4456 — [doi:10.1109/LRA.2023.3284378](https://doi.org/10.1109/LRA.2023.3284378)
- **Gap:** safety-relevant action constraints in an algorithm benchmark.
- **Why it matters:** four control tasks, four constraint families, thirteen algorithms, ten seeds and a public implementation.
- **Caveat:** final venue is RA-L 2023, not the ICRA 2024 clue in the search result; no separate collision rate is reported.
- **Provisional assessment:** safety explicit; reliability proxy; robustness indirect; resilience absent.
- **Suggested id:** `action-constrained-rl`

## 29. RMMBench

- **Authors / year:** Li et al. (2026)
- **Venue / DOI:** CoRL 2026 — [OpenReview](https://openreview.net/forum?id=Nxn1pyNZpE)
- **Gap:** distribution-shift robustness and reflection-based replanning.
- **Why it matters:** fixed-config mobile-manipulation scenarios with randomized categories, poses and textures, and a reflection score for restored task progress.
- **Caveat:** v1 says 70 scenarios while v2 and the project say 90; simulation-only and only three episodes per task.
- **Provisional assessment:** safety indirect; reliability proxy; robustness explicit; resilience explicit.
- **Suggested id:** `rmmbench`

## 30. ManipBench

- **Authors / year:** Zhao et al. (2025)
- **Venue / DOI:** CoRL 2025 / PMLR 305 — [PMLR](https://proceedings.mlr.press/v305/zhao25a.html)
- **Gap:** aggregate manipulation reasoning scores with real-world transfer.
- **Why it matters:** 12,617 MCQs, category-level coefficient of variation and seven unseen real tasks with three trials each.
- **Caveat:** proxy-only dependability evidence and static MCQ evaluation; manual review required. Model count differs between v2 and the PMLR abstract.
- **Provisional assessment:** safety proxy; reliability proxy; robustness proxy; resilience absent.
- **Suggested id:** `manipbench`

Third-sweep searches run on 20 November 2026:

- `find_benchmarks.py search --source=both --max=20 "robot benchmark safety robustness reliability resilience"`
- `find_benchmarks.py search --source=both --max=20 "robotics challenge leaderboard collision safety benchmark"`
- `find_benchmarks.py search --source=both --max=20 "robot failure recovery benchmark repeated trials restoration"`
- `find_benchmarks.py search --source=both --max=20 "robot fault injection benchmark sensor degradation manipulation"`
- `find_benchmarks.py search --source=both --max=20 "robot resilience benchmark disturbance recovery autonomous"`
- Six complementary web searches covering peer-reviewed robotics benchmarks, challenges, driving safety, manipulation faults, mobile-robot reliability and resilience; plus four title-targeted follow-up searches for action-constrained RL, RACER, RMMBench and ManipBench.

Three raw hits were duplicates (`BARN`, `balance-resilience`, `REPAIR-Bench`) and were skipped. Twelve papers were
screened out and recorded in [`exclusions.md`](exclusions.md). Nothing was added to `../references.bib`,
`../sections/` or the paper PDF.

---

## Third sweep — targeted robots-or-drones-only rerun, 20 November 2026

The following records apply the reusable screening prompt in [`inclusion_prompt.md`](inclusion_prompt.md). Each accepted paper has a provisional `status: "candidate"` entry in `db/entries/`; the three borderline papers use `status: "borderline"` so they appear in the website's **Borderline / manual review** filter. The detailed local dependability evidence is in each entry. "Borderline" means proxy-only dependability evidence and requires manual review before manuscript use.

## 31. α³-Bench: A Unified Benchmark of Safety, Robustness, and Efficiency for LLM-Based UAV Agents over 6G Networks

- **Authors / year:** Mohamed Amine Ferrag, Abderrahmane Lakas, Merouane Debbah (2026)
- **Venue / DOI:** IEEE Open Journal of Intelligent Transportation Systems 7, 1851–1874 — https://doi.org/10.1109/ojits.2026.3713296
- **Benchmark:** α³-Bench (suite)
- **Decision:** include
- **Provisional entry:** `alpha3-bench`
- **Dependability:** safety explicit; reliability indirect; robustness explicit; resilience absent

## 32. BEDI: A Comprehensive Benchmark for Evaluating Embodied Agents on UAVs

- **Authors / year:** Mingning Guo et al. (2026)
- **Venue / DOI:** ISPRS Journal of Photogrammetry and Remote Sensing — https://doi.org/10.1016/j.isprsjprs.2026.01.013
- **Benchmark:** BEDI (suite)
- **Decision:** include
- **Provisional entry:** `bedi`
- **Dependability:** safety absent; reliability indirect; robustness explicit; resilience absent

## 33. OopsieVerse: A Safety Benchmark with Damage-Aware Simulation for Robot Manipulation

- **Authors / year:** Arnav Balaji, Arpit Bahety, Sriniket Ambatipudi, Daniel Lam, Junhong Xu, Roberto Martín-Martín (2026-07-13)
- **Venue / DOI:** Robotics: Science and Systems 2026 — https://doi.org/10.15607/rss.2026.xxii.098
- **Benchmark:** OopsieBench / DamageSim (suite)
- **Decision:** include
- **Provisional entry:** `oopsiebench`
- **Dependability:** safety explicit; reliability explicit; robustness explicit; resilience absent

## 34. Arena-Rosnav 2.0: A Development and Benchmarking Platform for Robot Navigation in Highly Dynamic Environments

- **Authors / year:** Linh Kästner et al. (2023-10)
- **Venue / DOI:** IEEE IROS 2023, pp. 11257–11264 — https://doi.org/10.1109/iros55552.2023.10342152
- **Benchmark:** Arena-Rosnav 2.0 (suite)
- **Decision:** include
- **Provisional entry:** `arena-rosnav-2`
- **Dependability:** safety explicit; reliability indirect; robustness explicit; resilience absent

## 35. HuNavSim: A ROS 2 Human Navigation Simulator for Benchmarking Human-Aware Robot Navigation

- **Authors / year:** Noé Pérez-Higueras, Roberto Otero et al. (2023-11)
- **Venue / DOI:** IEEE Robotics and Automation Letters 8(11), 7130–7137 — https://doi.org/10.1109/lra.2023.3316072
- **Benchmark:** HuNavSim (suite)
- **Decision:** include
- **Provisional entry:** `hunavsim`
- **Dependability:** safety explicit; reliability indirect; robustness indirect; resilience absent

## 36. SocialGym: A Framework for Benchmarking Social Robot Navigation

- **Authors / year:** Jarrett Holtz et al. (2022-10)
- **Venue / DOI:** IEEE IROS 2022 — https://doi.org/10.1109/iros47612.2022.9982021
- **Benchmark:** SocialGym (suite)
- **Decision:** include
- **Provisional entry:** `socialgym`
- **Dependability:** safety explicit; reliability indirect; robustness indirect; resilience absent

## 37. Human-Robot Gym: Benchmarking Reinforcement Learning in Human-Robot Collaboration

- **Authors / year:** Jakob Thumm et al. (2024-05-13)
- **Venue / DOI:** IEEE ICRA 2024, pp. 7405–7411 — https://doi.org/10.1109/icra57147.2024.10610705
- **Benchmark:** Human-Robot Gym (suite)
- **Decision:** include
- **Provisional entry:** `human-robot-gym`
- **Dependability:** safety explicit; reliability indirect; robustness indirect; resilience absent

## 38. RoboCerebra: A Large-scale Benchmark for Long-horizon Robotic Manipulation Evaluation

- **Authors / year:** Songhao Han et al. (2025)
- **Venue / DOI:** NeurIPS 2025 — https://doi.org/10.52202/085713-4031
- **Benchmark:** RoboCerebra (suite)
- **Decision:** include
- **Provisional entry:** `robocerebra`
- **Dependability:** safety indirect; reliability indirect; robustness explicit; resilience indirect

## 39. DexH2R: A Benchmark for Dynamic Dexterous Grasping in Human-To-Robot Handover

- **Authors / year:** Youzhuo Wang et al. (2025-10-19)
- **Venue / DOI:** IEEE/CVF ICCV 2025 — https://doi.org/10.1109/iccv51701.2025.01180
- **Benchmark:** DexH2R (suite)
- **Decision:** include
- **Provisional entry:** `dexh2r`
- **Dependability:** safety explicit; reliability indirect; robustness indirect; resilience absent

## 40. UAV-ON: A Benchmark for Open-World Object Goal Navigation with Aerial Agents

- **Authors / year:** Jianqiang Xiao et al. (2025-10-25)
- **Venue / DOI:** ACM International Conference on Multimedia 2025 — https://doi.org/10.1145/3746027.3758251
- **Benchmark:** UAV-ON (suite)
- **Decision:** include
- **Provisional entry:** `uav-on`
- **Dependability:** safety explicit; reliability indirect; robustness explicit; resilience absent

## 41. A dataset and benchmark for robotic cloth unfolding grasp selection: The ICRA 2024 Cloth Competition

- **Authors / year:** Victor-Louis De Gusseme et al. (2025-08-22 online; 2026 issue)
- **Venue / DOI:** The International Journal of Robotics Research — https://doi.org/10.1177/02783649251414885
- **Benchmark:** ICRA 2024 Cloth Competition benchmark (competition)
- **Decision:** include
- **Provisional entry:** `icra-2024-cloth-competition`
- **Dependability:** safety indirect; reliability explicit; robustness indirect; resilience absent

## 42. A multi-user multi-robot multi-goal multi-device human-robot interaction manipulation benchmark

- **Authors / year:** Akito Yoshida et al. (2025-09-25)
- **Venue / DOI:** Frontiers in Robotics and AI 12 — https://doi.org/10.3389/frobt.2025.1528754
- **Benchmark:** M4Bench (suite)
- **Decision:** include
- **Provisional entry:** `m4bench`
- **Dependability:** safety absent; reliability indirect; robustness indirect; resilience absent

## 43. Quantitative Metrics for Benchmarking Human-Aware Robot Navigation

- **Authors / year:** Jarosław Karwowski, Wojciech Szynkiewicz (2023)
- **Venue / DOI:** IEEE Access 11 — https://doi.org/10.1109/access.2023.3299178
- **Benchmark:** Social Robot Planner Benchmark (SRPB) (suite)
- **Decision:** include
- **Provisional entry:** `social-robot-planner-benchmark`
- **Dependability:** safety explicit; reliability indirect; robustness indirect; resilience absent

## 44. Train Offline, Test Online: A Real Robot Learning Benchmark

- **Authors / year:** Gaoyue Zhou et al. (2023-05-29)
- **Venue / DOI:** IEEE ICRA 2023 — https://doi.org/10.1109/icra48891.2023.10160594
- **Benchmark:** Train Offline, Test Online (TOTO) (suite)
- **Decision:** include
- **Provisional entry:** `train-offline-test-online`
- **Dependability:** safety absent; reliability indirect; robustness explicit; resilience absent

## 45. RAMP: A Benchmark for Evaluating Robotic Assembly Manipulation and Planning

- **Authors / year:** Jack Collins, Mark Robson, Jun Yamada, Mohan Sridharan, Karol Janik, Ingmar Posner (2023-11-06)
- **Venue / DOI:** IEEE Robotics and Automation Letters 8(11), 6779–6786 — https://doi.org/10.1109/lra.2023.3330611
- **Benchmark:** RAMP (suite)
- **Decision:** include
- **Provisional entry:** `ramp`
- **Dependability:** safety absent; reliability explicit; robustness indirect; resilience absent

## 46. A Cross-Embodiment Gripper Benchmark for Rigid-Object Manipulation in Aerial and Industrial Robotics

- **Authors / year:** Marek Vagaš et al. (2026-03-25)
- **Venue / DOI:** IEEE Robotics and Automation Letters — https://doi.org/10.1109/lra.2026.3677707
- **Benchmark:** Cross-Embodiment Gripper Benchmark (CEGB) (suite)
- **Decision:** borderline — manual review required
- **Provisional entry:** `cross-embodiment-gripper-benchmark`
- **Dependability:** safety absent; reliability proxy; robustness proxy; resilience absent

## 47. AvoidBench: A high-fidelity vision-based obstacle avoidance benchmarking suite for multi-rotors

- **Authors / year:** Hang Yu, Guido C. H. E. de Croon, Christophe De Wagter (2023-05-29)
- **Venue / DOI:** IEEE ICRA 2023, pp. 9183–9189 — https://doi.org/10.1109/ICRA48891.2023.10161097
- **Benchmark:** AvoidBench (suite)
- **Decision:** include
- **Provisional entry:** `avoidbench`
- **Dependability:** safety explicit; reliability explicit; robustness indirect; resilience absent

## 48. Cooperative Aerial Robot Inspection Challenge: A Benchmark for Heterogeneous Multi-Uncrewed-Aerial-Vehicle Planning and Lessons Learned

- **Authors / year:** Muqing Cao, Thien-Minh Nguyen, Shenghai Yuan et al. (2025-07-14 online; 2026-06 issue)
- **Venue / DOI:** IEEE Robotics & Automation Magazine 33(2), 125–136 — https://doi.org/10.1109/MRA.2025.3584341
- **Benchmark:** Cooperative Aerial Robot Inspection Challenge (suite)
- **Decision:** include
- **Provisional entry:** `aerial-robot-inspection-challenge`
- **Dependability:** safety explicit; reliability explicit; robustness indirect; resilience absent

## 49. M-SET: Multi-Drone Swarm Intelligence Experimentation with Collision Avoidance Realism

- **Authors / year:** Chuhao Qin, Alexander Robins, Callum Lillywhite-Roake et al. (2024-09-09)
- **Venue / DOI:** IEEE LCN 2024, pp. 1–7 — https://doi.org/10.1109/LCN60385.2024.10639825
- **Benchmark:** M-SET (suite)
- **Decision:** include
- **Provisional entry:** `m-set`
- **Dependability:** safety explicit; reliability indirect; robustness explicit; resilience absent

## 50. FlightBench: Benchmarking Learning-Based Methods for Ego-Vision-Based Quadrotors Navigation

- **Authors / year:** Fei Gao et al. (2025-05-23)
- **Venue / DOI:** IEEE Robotics and Automation Letters — https://doi.org/10.1109/LRA.2025.3573167
- **Benchmark:** FlightBench (suite)
- **Decision:** include
- **Provisional entry:** `flightbench`
- **Dependability:** safety explicit; reliability explicit; robustness explicit; resilience absent

## 51. AT-Drone: Benchmarking Adaptive Teaming in Multi-Drone Pursuit

- **Authors / year:** Yang Li, Junfan Chen, Feng Xue et al. (2025-09)
- **Venue / DOI:** CoRL 2025 / PMLR 305, 1144–1161 — https://proceedings.mlr.press/v305/li25a.html
- **Benchmark:** AT-Drone (suite)
- **Decision:** include
- **Provisional entry:** `at-drone`
- **Dependability:** safety explicit; reliability explicit; robustness explicit; resilience absent

## 52. UAV-Flow Colosseo: A Real-World Benchmark for Flying-on-a-Word UAV Imitation Learning

- **Authors / year:** Xiangyu Wang, Donglin Yang, Yue Liao et al. (2025)
- **Venue / DOI:** NeurIPS 2025 poster / proceedings — https://doi.org/10.52202/085713-3391
- **Benchmark:** UAV-Flow Colosseo (suite)
- **Decision:** include
- **Provisional entry:** `uav-flow-colosseo`
- **Dependability:** safety absent; reliability explicit; robustness indirect; resilience absent

## 53. Evaluating Dynamic Environment Difficulty for Obstacle Avoidance Benchmarking

- **Authors / year:** Moji Shi, Gang Chen, Álvaro Serra-Gómez, Siyuan Wu, Javier Alonso-Mora (2024-10-14)
- **Venue / DOI:** IEEE IROS 2024, pp. 13679–13686 — https://doi.org/10.1109/IROS58592.2024.10802413
- **Benchmark:** Evaluating Dynamic Environment Difficulty for Obstacle Avoidance Benchmarking (suite)
- **Decision:** include
- **Provisional entry:** `dynamic-env-difficulty-avoidance`
- **Dependability:** safety explicit; reliability explicit; robustness explicit; resilience absent

## 54. A Sim-to-Real Deep Learning-Based Framework for Autonomous Nano-Drone Racing

- **Authors / year:** Lorenzo Lamberti, Elia Cereda, Gabriele Abbate et al. (2024-01-04)
- **Venue / DOI:** IEEE Robotics and Automation Letters 9(2) — https://doi.org/10.1109/LRA.2024.3349814
- **Benchmark:** A Sim-to-Real Deep Learning-Based Framework for Autonomous Nano-Drone Racing (suite)
- **Decision:** include
- **Provisional entry:** `nano-drone-racing`
- **Dependability:** safety explicit; reliability indirect; robustness explicit; resilience absent

## 55. A Benchmark Framework for Testing, Evaluation, and Comparison of Quadrotor Linear and Nonlinear Controllers

- **Authors / year:** Simone Martini, Margareta Stefanovic, Alessandro Rizzo et al. (2023-06-06)
- **Venue / DOI:** IEEE ICUAS 2023, pp. 471–478 — https://doi.org/10.1109/ICUAS57906.2023.10156106
- **Benchmark:** A Benchmark Framework for Testing, Evaluation, and Comparison of Quadrotor Linear and Nonlinear Controllers (suite)
- **Decision:** include
- **Provisional entry:** `quadrotor-controller-benchmark-framework`
- **Dependability:** safety indirect; reliability proxy; robustness explicit; resilience absent

## 56. The Power of Input: Benchmarking Zero-Shot Sim-to-Real Transfer of Reinforcement Learning Control Policies for Quadrotor Control

- **Authors / year:** Alberto Dionigi, Gabriele Costante, Giuseppe Loianno (2024-10-14)
- **Venue / DOI:** IEEE IROS 2024 — https://doi.org/10.1109/IROS58592.2024.10802831
- **Benchmark:** The Power of Input (suite)
- **Decision:** include
- **Provisional entry:** `power-of-input`
- **Dependability:** safety indirect; reliability explicit; robustness explicit; resilience absent

## 57. DynaBARN: Benchmarking Metric Ground Navigation in Dynamic Environments

- **Authors / year:** Anirudh Nair, Fulin Jiang, Kang Hou, Zifan Xu, Shuozhe Li, Xuesu Xiao, Peter Stone (2022-11-08)
- **Venue / DOI:** 2022 IEEE International Symposium on Safety, Security, and Rescue Robotics (SSRR), pp. 347-352 — https://doi.org/10.1109/SSRR56537.2022.10018758
- **Benchmark:** DynaBARN (suite)
- **Decision:** include
- **Provisional entry:** `dynabarn`
- **Dependability:** safety explicit; reliability indirect; robustness explicit; resilience absent

## 58. SOCIALGYM 2.0: Simulator for Multi-Robot Learning and Navigation in Shared Human Spaces

- **Authors / year:** Rohan Chandra, Zayne Sprague, Joydeep Biswas (2024-03-24)
- **Venue / DOI:** Proceedings of the AAAI Conference on Artificial Intelligence 38(21), pp. 23778-23780 — https://doi.org/10.1609/aaai.v38i21.30562
- **Benchmark:** Social Mini-game Benchmarks (suite)
- **Decision:** include
- **Provisional entry:** `socialgym-2`
- **Dependability:** safety explicit; reliability indirect; robustness indirect; resilience absent

## 59. Benchmarking Reinforcement Learning Techniques for Autonomous Navigation

- **Authors / year:** Zifan Xu, Bo Liu, Xuesu Xiao, Anirudh Nair, Peter Stone (2023-05-29)
- **Venue / DOI:** 2023 IEEE International Conference on Robotics and Automation (ICRA), pp. 9224-9230 — https://doi.org/10.1109/ICRA48891.2023.10160583
- **Benchmark:** RLNavBenchmark (suite)
- **Decision:** include
- **Provisional entry:** `rlnavbenchmark`
- **Dependability:** safety explicit; reliability indirect; robustness explicit; resilience proxy

## 60. A Benchmark for Multi-Robot Planning in Realistic, Complex and Cluttered Environments

- **Authors / year:** Simon Schaefer, Luigi Palmieri, Lukas Heuer, Ruediger Dillmann, Sven Koenig, Alexander Kleiner (2023-05-29)
- **Venue / DOI:** 2023 IEEE International Conference on Robotics and Automation (ICRA), pp. 9231-9237 — https://doi.org/10.1109/ICRA48891.2023.10161005
- **Benchmark:** MRP-Bench (suite)
- **Decision:** include
- **Provisional entry:** `mrp-bench`
- **Dependability:** safety explicit; reliability indirect; robustness indirect; resilience proxy

## 61. Benchmarking Multi-Robot Coordination in Realistic, Unstructured Human-Shared Environments

- **Authors / year:** Lukas Heuer, Luigi Palmieri, Anna Mannucci, Sven Koenig, Martin Magnusson (2024-05-13)
- **Venue / DOI:** 2024 IEEE International Conference on Robotics and Automation (ICRA), pp. 14541-14547 — https://doi.org/10.1109/ICRA57147.2024.10611005
- **Benchmark:** REMROC (suite)
- **Decision:** include
- **Provisional entry:** `remroc`
- **Dependability:** safety proxy; reliability indirect; robustness explicit; resilience proxy

## 62. Taking the First Step Toward Autonomous Quadruped Robots: The Quadruped Robot Challenge at ICRA 2023 in London [Competitions]

- **Authors / year:** Adam Jacoff, Jeongmin Jeon, Oliver Huke, Dimitrios Kanoulas, Seehoon Ha, Donghyun Kim, Hyungpil Moon (2023-09)
- **Venue / DOI:** IEEE Robotics & Automation Magazine 30(3), pp. 154-158 — https://doi.org/10.1109/MRA.2023.3293296
- **Benchmark:** Quadruped Robot Challenge 2023 (QRC) (suite)
- **Decision:** include
- **Provisional entry:** `quadruped-robot-challenge-2023`
- **Dependability:** safety indirect; reliability indirect; robustness explicit; resilience proxy

## 63. Demonstrating Arena 3.0: Advancing Social Navigation in Collaborative and Highly Dynamic Environments

- **Authors / year:** Linh Kästner, Volodymyir Shcherbyna, Huajian Zeng, Tuan Anh Le, Maximilian Ho-Kyoung Schreff, Halid Osmaev, Nam Truong Tran, Diego Diaz, Jan Golebiowski, Harold Soh, Jens Lambrecht (2024-07-15)
- **Venue / DOI:** Robotics: Science and Systems 2024 (RSS XX) — https://doi.org/10.15607/rss.2024.xx.074
- **Benchmark:** Arena 3.0 benchmark task mode (suite)
- **Decision:** include
- **Provisional entry:** `arena-3`
- **Dependability:** safety explicit; reliability indirect; robustness indirect; resilience absent

## 64. Composable and executable scenarios for simulation-based testing of mobile robots

- **Authors / year:** Argentina Ortega, Samuel Parra, Sven Schneider, Nico Hochgeschwender (2024-08-02)
- **Venue / DOI:** Frontiers in Robotics and AI 11:1363281 — https://doi.org/10.3389/frobt.2024.1363281
- **Benchmark:** Composable and executable scenario testing framework (suite)
- **Decision:** include
- **Provisional entry:** `composable-scenario-testing`
- **Dependability:** safety explicit; reliability indirect; robustness explicit; resilience proxy

## 65. ReDMan: reliable dexterous manipulation with safe reinforcement learning

- **Authors / year:** Yiran Geng, Jiaming Ji, Yuanpei Chen, Haoran Geng, Fangwei Zhong, Yaodong Yang (2025-08)
- **Venue / DOI:** Machine Learning 114(8), Article 189 — https://doi.org/10.1007/s10994-025-06825-x
- **Benchmark:** ReDMan (suite)
- **Decision:** include
- **Provisional entry:** `redman`
- **Dependability:** safety explicit; reliability indirect; robustness indirect; resilience absent

## 66. Towards Building AI-CPS with NVIDIA Isaac Sim: An Industrial Benchmark and Case Study for Robotics Manipulation

- **Authors / year:** Zhehua Zhou, Jiayang Song, Xuan Xie, Zhan Shu, Lei Ma, Dikai Liu, Jianxiong Yin, Simon See (2024-04-14)
- **Venue / DOI:** ICSE-SEIP 2024, pp. 263-274 — https://doi.org/10.1145/3639477.3639740
- **Benchmark:** Isaac Sim industrial manipulation benchmark (suite)
- **Decision:** include
- **Provisional entry:** `isaac-sim-industrial-benchmark`
- **Dependability:** safety explicit; reliability indirect; robustness explicit; resilience absent

## 67. SubT-MRS Dataset: Pushing SLAM Towards All-weather Environments

- **Authors / year:** Shibo Zhao, Yuanjun Gao, Tianhao Wu, Damanpreet Singh, Rushan Jiang, Haoxiang Sun, Mansi Sarawata, Yuheng Qiu, Warren Whittaker, Ian Higgins, Yi Du, Shaoshu Su, Can Xu, John Keller, Jay Karhade, Lucas Nogueira, Sourojit Saha, Ji Zhang, Wenshan Wang, Chen Wang, Sebastian Scherer (2024-06)
- **Venue / DOI:** CVPR 2024, pp. 22647-22657 — https://doi.org/10.1109/CVPR52733.2024.02137
- **Benchmark:** SubT-MRS (suite)
- **Decision:** include
- **Provisional entry:** `subt-mrs`
- **Dependability:** safety absent; reliability indirect; robustness explicit; resilience absent

## 68. Towards Robust Sensor-Fusion Ground SLAM: A Comprehensive Benchmark and A Resilient Framework

- **Authors / year:** Deteng Zhang, Junjie Zhang, Yan Sun, Tao Li, Hao Yin, Hongzhao Xie, Jie Yin (2025-10-19)
- **Venue / DOI:** IROS 2025 — https://doi.org/10.1109/iros60139.2025.11247507
- **Benchmark:** M3DGR / Ground-Fusion++ (suite)
- **Decision:** include
- **Provisional entry:** `m3dgr-ground-fusion`
- **Dependability:** safety absent; reliability indirect; robustness explicit; resilience proxy

## 69. GUARD: A Safe Reinforcement Learning Benchmark

- **Authors / year:** Weiye Zhao, Yifan Sun, Feihan Li, Rui Chen, Ruixuan Liu, Tianhao Wei, Changliu Liu (2024-03)
- **Venue / DOI:** Transactions on Machine Learning Research, 03/2024 — https://openreview.net/forum?id=kZFKwApeQO
- **Benchmark:** GUARD (suite)
- **Decision:** include
- **Provisional entry:** `guard`
- **Dependability:** safety explicit; reliability indirect; robustness indirect; resilience proxy

## 70. Geometric Red-Teaming for Robotic Manipulation

- **Authors / year:** Divyam Goel, Yufei Wang, Tiancheng Wu, Guixiu Qiao, Pavel Piliptchak, David Held, Zackory Erickson (2025-10-07)
- **Venue / DOI:** CoRL 2025 / PMLR 305, 41-67 — https://proceedings.mlr.press/v305/goel25a.html
- **Benchmark:** CrashShapes / geometric red-teaming framework (suite)
- **Decision:** include
- **Provisional entry:** `crashshapes`
- **Dependability:** safety indirect; reliability indirect; robustness explicit; resilience proxy

## 71. AutoEval: Autonomous Evaluation of Generalist Robot Manipulation Policies in the Real World

- **Authors / year:** Zhiyuan Zhou, Pranav Atreya, You Liang Tan, Karl Pertsch, Sergey Levine (2025-10-07)
- **Venue / DOI:** CoRL 2025 / PMLR 305, 1997-2017 — https://proceedings.mlr.press/v305/zhou25a.html
- **Benchmark:** AutoEval / Bridge-AutoEval (suite)
- **Decision:** include
- **Provisional entry:** `autoeval`
- **Dependability:** safety indirect; reliability explicit; robustness indirect; resilience explicit

## 72. RoboArena: Distributed Real-World Evaluation of Generalist Robot Policies

- **Authors / year:** Pranav Atreya, Karl Pertsch, Tony Lee, Moo Jin Kim, Arhan Jain, Artur Kuramshin, Cyrus Neary, Edward S. Hu, Kanav Arora, Kirsty Ellis, Luca Macesanu, Matthew Leonard, Meedeum Cho, Ozgur Aslan, Shivin Dass, Tony Wang, Xingfang Yuan, Abhishek Gupta, Dinesh Jayaraman, Glen Berseth, Kostas Daniilidis, Roberto Martín-Martín, Youngwoon Lee, Percy Liang, Chelsea Finn, Sergey Levine (2025-10-07)
- **Venue / DOI:** CoRL 2025 / PMLR 305, 336-364 — https://proceedings.mlr.press/v305/atreya25a.html
- **Benchmark:** RoboArena (suite)
- **Decision:** include
- **Provisional entry:** `roboarena`
- **Dependability:** safety indirect; reliability explicit; robustness proxy; resilience absent

## 73. VLATest: Testing and Evaluating Vision-Language-Action Models for Robotic Manipulation

- **Authors / year:** Zhijie Wang, Zhehua Zhou, Jiayang Song, Yuheng Huang, Zhan Shu, Lei Ma (2025-06-19)
- **Venue / DOI:** Proceedings of the ACM on Software Engineering 2(FSE), Article FSE073, pp. 1615-1638 — https://doi.org/10.1145/3729343
- **Benchmark:** VLATest (suite)
- **Decision:** include
- **Provisional entry:** `vlatest`
- **Dependability:** safety proxy; reliability indirect; robustness explicit; resilience absent

## 74. Phantom Menace: Exploring and Enhancing the Robustness of VLA Models Against Physical Sensor Attacks

- **Authors / year:** Xuancun Lu, Jiaxiang Chen, Shilin Xiao, Zizhi Jin, Zhangrui Chen, Hanwen Yu, Bohan Qian, Ruochen Zhou, Xiaoyu Ji, Wenyuan Xu (2026-03-14)
- **Venue / DOI:** AAAI 2026, 40(42), pp. 35689-35697 — https://doi.org/10.1609/aaai.v40i42.40881
- **Benchmark:** Real-Sim-Real physical sensor-attack framework (suite)
- **Decision:** include
- **Provisional entry:** `phantom-menace`
- **Dependability:** safety indirect; reliability indirect; robustness explicit; resilience proxy

## 75. A Comprehensive Study on Drones Resilience in the Presence of Inertial Measurement Unit Faults

- **Authors / year:** Anamta Khan, Naghmeh Ivaki, Henrique Madeira (2024-06-24)
- **Venue / DOI:** DSN 2024, pp. 316-323 — https://doi.org/10.1109/DSN58291.2024.00040
- **Benchmark:** UAV IMU fault-injection/resilience protocol (suite)
- **Decision:** include
- **Provisional entry:** `uav-imu-fault-resilience`
- **Dependability:** safety explicit; reliability indirect; robustness explicit; resilience proxy

## 76. MIXED-SENSE: A Mixed Reality Sensor Emulation Framework for Test and Evaluation of UAVs Against False Data Injection Attacks

- **Authors / year:** Kartik A. Pant, Li-Yu Lin, Jaehyeok Kim, Worawis Sribunma, James M. Goppert, Inseok Hwang (2024-10-14)
- **Venue / DOI:** IROS 2024, pp. 12414-12419 — https://doi.org/10.1109/IROS58592.2024.10802327
- **Benchmark:** MIXED-SENSE (suite)
- **Decision:** include
- **Provisional entry:** `mixed-sense`
- **Dependability:** safety indirect; reliability indirect; robustness explicit; resilience explicit

## 77. MAVFI: An End-to-End Fault Analysis Framework with Anomaly Detection and Recovery for Micro Aerial Vehicles

- **Authors / year:** Yu-Shun Hsiao, Zishen Wan, Tianyu Jia, Radhika Ghosal, Abdulrahman Mahmoud, Arijit Raychowdhury, David Brooks, Gu-Yeon Wei, Vijay Janapa Reddi (2023-04)
- **Venue / DOI:** DATE 2023, pp. 1-6 — https://doi.org/10.23919/DATE56975.2023.10137246
- **Benchmark:** MAVFI (suite)
- **Decision:** include
- **Provisional entry:** `mavfi`
- **Dependability:** safety explicit; reliability indirect; robustness explicit; resilience explicit

## 78. Case Study: ROS-Based Fault Injection for Risk Analysis of Robotic Manipulator

- **Authors / year:** Yuliang Ma, Philipp Grimmeisen, Andrey Morozov (2023-08-26)
- **Venue / DOI:** 2023 IEEE 19th CASE, pp. 1-6 — https://doi.org/10.1109/CASE56687.2023.10260634
- **Benchmark:** ROS/Gazebo fault-injection risk-analysis protocol (suite)
- **Decision:** include
- **Provisional entry:** `ros-fault-injection-risk-analysis`
- **Dependability:** safety explicit; reliability indirect; robustness explicit; resilience absent

## 79. ROEP: A Robotics-Oriented Evaluation Protocol for Deployment-Facing Vision-Language-Action Manipulation Policies

- **Authors / year:** Sangwoo Han, Hyunguk Choi (2026-07-27)
- **Venue / DOI:** Sensors 26(15), 4757 — https://doi.org/10.3390/s26154757
- **Benchmark:** ROEP (suite)
- **Decision:** include
- **Provisional entry:** `roep`
- **Dependability:** safety proxy; reliability explicit; robustness explicit; resilience proxy

## 80. Revisiting Reward Design and Evaluation for Robust Humanoid Standing and Walking

- **Authors / year:** Bart van Marum, Aayam Shrestha, Helei Duan, Pranay Dugar, Jeremy Dao, Alan Fern (2024-10-14)
- **Venue / DOI:** IROS 2024, pp. 11256-11263 — https://doi.org/10.1109/IROS58592.2024.10802680
- **Benchmark:** Robust SaW benchmarking framework (suite)
- **Decision:** include
- **Provisional entry:** `robust-saw`
- **Dependability:** safety explicit; reliability indirect; robustness explicit; resilience absent

## 81. Generating a Terrain-Robustness Benchmark for Legged Locomotion: A Prototype via Terrain Authoring and Active Learning

- **Authors / year:** Chong Zhang, Lizhi Yang (2023-05-29)
- **Venue / DOI:** ICRA 2023, pp. 9190-9196 — https://doi.org/10.1109/ICRA48891.2023.10160522
- **Benchmark:** Terrain-Robustness Benchmark (suite)
- **Decision:** include
- **Provisional entry:** `terrain-robustness-benchmark`
- **Dependability:** safety indirect; reliability indirect; robustness explicit; resilience proxy

## 82. On Safety Testing, Validation, and Characterization with Scenario-Sampling: A Case Study of Legged Robots

- **Authors / year:** Bowen Weng, Guillermo A. Castillo, Wei Zhang, Ayonga Hereid (2022-10-23)
- **Venue / DOI:** IROS 2022, pp. 5179-5186 — https://doi.org/10.1109/IROS47612.2022.9981359
- **Benchmark:** Scenario-sampling safety-testing framework (suite)
- **Decision:** include
- **Provisional entry:** `scenario-sampling-safety-testing`
- **Dependability:** safety explicit; reliability indirect; robustness explicit; resilience absent

## 83. Towards Standardized Disturbance Rejection Testing of Legged Robot Locomotion with Linear Impactor: A Preliminary Study, Observations, and Implications

- **Authors / year:** Bowen Weng, Guillermo A. Castillo, Yun-Seok Kang, Ayonga Hereid (2024-05-13)
- **Venue / DOI:** ICRA 2024, pp. 9946-9952 — https://doi.org/10.1109/ICRA57147.2024.10610064
- **Benchmark:** Standardized linear-impactor disturbance test (suite)
- **Decision:** include
- **Provisional entry:** `linear-impactor-disturbance-test`
- **Dependability:** safety explicit; reliability indirect; robustness explicit; resilience absent

## 84. On the Comparability and Optimal Aggressiveness of the Adversarial Scenario-Based Safety Testing of Robots

- **Authors / year:** Bowen Weng, Guillermo A. Castillo, Wei Zhang, Ayonga Hereid (2023-05-04)
- **Venue / DOI:** IEEE Transactions on Robotics 39(4), 3299-3318 — https://doi.org/10.1109/TRO.2023.3267020
- **Benchmark:** Adversarial scenario-based safety testing framework (suite)
- **Decision:** include
- **Provisional entry:** `adversarial-scenario-safety-testing`
- **Dependability:** safety explicit; reliability indirect; robustness explicit; resilience absent

## 85. HumanoidBench: Simulated Humanoid Benchmark for Whole-Body Locomotion and Manipulation

- **Authors / year:** Carmelo Sferrazza, Dun-Ming Huang, Xingyu Lin, Youngwoon Lee, Pieter Abbeel (2024-07-15)
- **Venue / DOI:** RSS 2024 — https://doi.org/10.15607/RSS.2024.XX.061
- **Benchmark:** HumanoidBench (suite)
- **Decision:** include
- **Provisional entry:** `humanoidbench`
- **Dependability:** safety indirect; reliability indirect; robustness indirect; resilience absent

## 86. Rethinking Robustness Assessment: Adversarial Attacks on Learning-based Quadrupedal Locomotion Controllers

- **Authors / year:** Fan Shi, Chong Zhang, Takahiro Miki, Joonho Lee, Marco Hutter, Stelian Coros (2024-07-15)
- **Venue / DOI:** RSS 2024 — https://doi.org/10.15607/RSS.2024.XX.057
- **Benchmark:** Sequential adversarial robustness assessment (suite)
- **Decision:** borderline — manual review required
- **Provisional entry:** `adversarial-quadrupedal-robustness`
- **Dependability:** safety proxy; reliability proxy; robustness proxy; resilience absent

## 87. Rough terrain navigation for a quadruped robot using deep reinforcement learning-based blind locomotion control and a stuck-escape strategy

- **Authors / year:** Kiyoshi Irie, Tomoaki Yoshida, Takaaki Matsuzawa, Taro Suzuki, Yoshitaka Hara, Masahiro Tomono (2025-10-13)
- **Venue / DOI:** Advanced Robotics 39(18), 1182-1198 — https://doi.org/10.1080/01691864.2025.2561643
- **Benchmark:** ICRA 2024 QRC course and scoring (competition)
- **Decision:** include
- **Provisional entry:** `quadruped-rough-terrain-navigation`
- **Dependability:** safety indirect; reliability indirect; robustness explicit; resilience proxy

## 88. A Standardized Benchmark for Humanoid Whole-Body Manipulation

- **Authors / year:** William Thibault, Francisco Javier Andrade Chavez, Katja Mombaur (2022-11-28)
- **Venue / DOI:** Humanoids 2022, pp. 608-615 — https://doi.org/10.1109/Humanoids53995.2022.10000141
- **Benchmark:** EUROBENCH whole-body manipulation (suite)
- **Decision:** include
- **Provisional entry:** `eurobench-whole-body-manipulation`
- **Dependability:** safety indirect; reliability indirect; robustness proxy; resilience absent

## 89. Optimization of Dynamic Sit-to-Stand Trajectories to Assess Whole-Body Motion Performance of the Humanoid Robot REEM-C

- **Authors / year:** Felix Aller, Monika Harant, Katja Mombaur (2022-06-28)
- **Venue / DOI:** Frontiers in Robotics and AI 9, 898696 — https://doi.org/10.3389/frobt.2022.898696
- **Benchmark:** EUROBENCH Sit-to-Stand benchmark (suite)
- **Decision:** include
- **Provisional entry:** `eurobench-sit-to-stand`
- **Dependability:** safety absent; reliability indirect; robustness proxy; resilience absent

## 90. The Design of the Barkour Benchmark for Robot Agility

- **Authors / year:** Wenhao Yu, Ken Caluwaerts, Atil Iscen, J. Chase Kew, Tingnan Zhang, Daniel Freeman, Lisa Lee, Stefano Saliceti, Vincent Zhuang, Nathan Batchelor, Steven Bohez, Federico Casarini, Jose Enrique Chen, Erwin Coumans, Adil Dostmohamed, Gabriel Dulac-Arnold, Alejandro Escontrela, Erik Frey, Roland Hafner, Deepali Jain, Bauyrjan Jyenis, Yuheng Kuang, Edward Lee, Ofir Nachum, Ken Oslund, Francesco Romano, Fereshteh Sadeghi, Baruch Tabanpour, Daniel Zheng, Michael Neunert, Raia Hadsell, Nicolas Heess, Francesco Nori, Jeff Seto, Carolina Parada, Vikas Sindhwani, Vincent Vanhoucke, Jie Tan, Kuang-Huei Lee (2024-10-14)
- **Venue / DOI:** IROS 2024, pp. 6818-6825 — https://doi.org/10.1109/IROS58592.2024.10801377
- **Benchmark:** Barkour (competition)
- **Decision:** include
- **Provisional entry:** `barkour`
- **Dependability:** safety indirect; reliability indirect; robustness indirect; resilience proxy

## 91. A Real-World Quadrupedal Locomotion Benchmark for Offline Reinforcement Learning

- **Authors / year:** Hongyin Zhang, Shuyu Yang, Donglin Wang (2024-06-30)
- **Venue / DOI:** IJCNN 2024, pp. 1-7 — https://doi.org/10.1109/IJCNN60899.2024.10650813
- **Benchmark:** Real-world quadrupedal offline-RL benchmark (suite)
- **Decision:** include
- **Provisional entry:** `quadrupedal-offline-rl-benchmark`
- **Dependability:** safety absent; reliability indirect; robustness indirect; resilience absent

## 92. Rock Climbing Benchmark for Humanoid Robots

- **Authors / year:** Jacky Baltes, Saeed Saeedvand (2022-08-24)
- **Venue / DOI:** ARIS 2022, pp. 1-4 — https://doi.org/10.1109/ARIS56205.2022.9910449
- **Benchmark:** Humanoid rock climbing benchmark (competition)
- **Decision:** borderline — manual review required
- **Provisional entry:** `humanoid-rock-climbing`
- **Dependability:** safety proxy; reliability absent; robustness proxy; resilience absent

## 93. Benchmarking Offline Reinforcement Learning on Real-Robot Hardware

- **Authors / year:** Nico Gürtler, Sebastian Blaes, Pavel Kolev, Felix Widmaier, Manuel Wüthrich, Stefan Bauer, Bernhard Schölkopf, Georg Martius (2023)
- **Venue / DOI:** ICLR 2023 — https://iclr.cc/virtual/2023/oral/12548
- **Benchmark:** TriFinger offline RL benchmark (suite)
- **Decision:** include
- **Provisional entry:** `trifinger-offline-rl`
- **Dependability:** safety absent; reliability indirect; robustness explicit; resilience absent

## 94. Autonomous Ground Navigation in Highly Constrained Spaces: Lessons Learned From the Benchmark Autonomous Robot Navigation Challenge at ICRA 2022 [Competitions]

- **Authors / year:** Xuesu Xiao, Zifan Xu, Zizhao Wang, Yunlong Song, Garrett Warnell, Peter Stone, et al. (2022-12-07)
- **Venue / DOI:** IEEE Robotics & Automation Magazine 29(4), 148–156 — https://doi.org/10.1109/mra.2022.3213466
- **Benchmark:** BARN Challenge at ICRA 2022 (competition)
- **Decision:** include
- **Provisional entry:** `barn-challenge-2022`
- **Dependability:** safety explicit; reliability indirect; robustness indirect; resilience absent

## 95. Real Robot Challenge: A Robotics Competition in the Cloud

- **Authors / year:** Stefan Bauer, Manuel Wüthrich, Felix Widmaier, Annika Buchholz, Sebastian Stark, Anirudh Goyal, et al. (2022-07-20)
- **Venue / DOI:** Proceedings of Machine Learning Research 176, NeurIPS 2021 Competitions and Demonstrations Track — https://proceedings.mlr.press/v176/bauer22a.html
- **Benchmark:** Real Robot Challenge (RRC) (challenge)
- **Decision:** include
- **Provisional entry:** `real-robot-challenge`
- **Dependability:** safety absent; reliability proxy; robustness indirect; resilience absent

## 96. Continual World: A Robotic Benchmark For Continual Reinforcement Learning

- **Authors / year:** Maciej Wołczyk, Michał Zając, Razvan Pascanu, Łukasz Kuciński, Piotr Miłoś (2021-12-06)
- **Venue / DOI:** NeurIPS 2021 Datasets and Benchmarks Track — https://proceedings.neurips.cc/paper_files/paper/2021/hash/ef8446f35513a8d6aa2308357a268a7e-Abstract.html
- **Benchmark:** Continual World (CW10/CW20) (suite)
- **Decision:** include
- **Provisional entry:** `continual-world`
- **Dependability:** safety absent; reliability indirect; robustness proxy; resilience absent

## 97. H2RBench: A Real-to-Sim Benchmark for Evaluating Human-to-Robot Transfer

- **Authors / year:** Chuyang Xiao et al. (2026)
- **Venue / DOI:** CoRL 2026 accepted paper 49 — https://arxiv.org/abs/2609.24778
- **Benchmark:** H2RBench (suite)
- **Decision:** include
- **Provisional entry:** `h2rbench`
- **Dependability:** safety absent; reliability indirect; robustness proxy; resilience absent

## 98. HARP-Bench: Benchmarking Robot Manipulation Around Active Humans

- **Authors / year:** Qinhong Zhou et al. (2026)
- **Venue / DOI:** CoRL 2026 accepted paper 89 — https://arxiv.org/abs/2611.11123
- **Benchmark:** HARP-Bench (suite)
- **Decision:** include
- **Provisional entry:** `harp-bench`
- **Dependability:** safety explicit; reliability indirect; robustness indirect; resilience indirect

## 99. Latency-Aware Benchmarking of Large Language Models for Natural-Language Robot Navigation in ROS 2

- **Authors / year:** Manjulika Das et al. (2026-01-16)
- **Venue / DOI:** Sensors 26(2), 608 — https://doi.org/10.3390/s26020608
- **Benchmark:** Latency-aware multi-LLM / multi-planner ROS 2 navigation framework (suite)
- **Decision:** include
- **Provisional entry:** `latency-aware-ros2-navigation`
- **Dependability:** safety absent; reliability indirect; robustness absent; resilience absent

## 100. R2HandoverSim: A Simulation Framework and Benchmark for Robot-to-Human Object Handovers

- **Authors / year:** Hanxin Zhang et al. (2026)
- **Venue / DOI:** IROS 2026, Lightning Talks, paper 3330 — https://arxiv.org/abs/2606.21011
- **Benchmark:** R2HandoverSim (suite)
- **Decision:** include
- **Provisional entry:** `r2handoversim`
- **Dependability:** safety explicit; reliability indirect; robustness indirect; resilience absent

## 101. BEHAVIOR Robot Suite: Streamlining Real-World Whole-Body Manipulation for Everyday Household Activities

- **Authors / year:** Yunfan Jiang et al. (2025)
- **Venue / DOI:** CoRL 2025, PMLR volume 305 — https://doi.org/10.5555/3721488.3721616
- **Benchmark:** BEHAVIOR Robot Suite (BRS) (suite)
- **Decision:** include
- **Provisional entry:** `behavior-robot-suite`
- **Dependability:** safety explicit; reliability indirect; robustness indirect; resilience absent

## 102. Benchmarking Massively Parallelized Multi-Task Reinforcement Learning for Robotics Tasks

- **Authors / year:** Joshi, Viraj et al. (2025)
- **Venue / DOI:** Reinforcement Learning Journal (RLC 2025), Paper 140 — https://rlj.cs.umass.edu/2025/papers/Paper140.html
- **Benchmark:** Massively parallelized MTRL benchmark (Meta-World MT10/MT50 and Parkour) (suite)
- **Decision:** include
- **Provisional entry:** `massively-parallelized-mtrl`
- **Dependability:** safety absent; reliability indirect; robustness indirect; resilience absent

## 103. FLAME: A Federated Learning Benchmark for Robotic Manipulation

- **Authors / year:** Santiago Bou Betran et al. (2025)
- **Venue / DOI:** IROS 2025 — https://doi.org/10.1109/iros60139.2025.11245937
- **Benchmark:** FLAME (Federated Learning Across Manipulation Environments) (suite)
- **Decision:** include
- **Provisional entry:** `flame`
- **Dependability:** safety absent; reliability indirect; robustness explicit; resilience absent

## 104. RoboMIND: Benchmark on Multi-embodiment Intelligence Normative Data for Robot Manipulation

- **Authors / year:** Kun Lun Wu et al. (2025-06-21)
- **Venue / DOI:** RSS 2025 — https://doi.org/10.15607/rss.2025.xxi.152
- **Benchmark:** RoboMIND multi-embodiment manipulation benchmark with Isaac Sim digital twin (suite)
- **Decision:** include
- **Provisional entry:** `robomind`
- **Dependability:** safety absent; reliability indirect; robustness proxy; resilience absent

## 105. When Robots Say No: The Empathic Ethical Disobedience Benchmark

- **Authors / year:** Dmytro Kuzmenko et al. (2026)
- **Venue / DOI:** HRI 2026 — https://doi.org/10.1145/3757279.3785547
- **Benchmark:** EED Gym (Empathic Ethical Disobedience Gym) (suite)
- **Decision:** include
- **Provisional entry:** `empathic-ethical-disobedience`
- **Dependability:** safety explicit; reliability indirect; robustness explicit; resilience absent

## 106. NeuronsGym: A Hybrid Framework and Benchmark for Robot Navigation With Sim2Real Policy Learning

- **Authors / year:** Haoran Li et al. (2024-11-11)
- **Venue / DOI:** IEEE Transactions on Emerging Topics in Computational Intelligence — https://doi.org/10.1109/tetci.2024.3488732
- **Benchmark:** NeuronsGym sim2real navigation benchmark / CoG RoboMaster sim2real challenge (challenge)
- **Decision:** include
- **Provisional entry:** `neuronsgym`
- **Dependability:** safety explicit; reliability indirect; robustness indirect; resilience absent

## 107. Performance measures to benchmark the grasping, manipulation, and assembly of deformable objects typical to manufacturing applications

- **Authors / year:** Kenneth Kimble, Justin Albrecht, Megan Zimmerman, Joe Falco (2022-11-21)
- **Venue / DOI:** Frontiers in Robotics and AI 9:999348 — https://doi.org/10.3389/frobt.2022.999348
- **Benchmark:** NIST deformable-object assembly benchmarks (suite)
- **Decision:** include
- **Provisional entry:** `nist-deformable-object-assembly`
- **Dependability:** safety absent; reliability indirect; robustness explicit; resilience absent

## 108. Real Robot Challenge 2022: Learning Dexterous Manipulation from Offline Data in the Real World

- **Authors / year:** Nico Gürtler, Felix Widmaier, Cansu Sancaktar, Sebastian Blaes, Pavel Kolev, et al. (2022-11-28)
- **Venue / DOI:** Proceedings of the NeurIPS 2022 Competitions Track, PMLR 220:133–150 — https://proceedings.mlr.press/v220/gurtler23a.html
- **Benchmark:** Real Robot Challenge 2022 (RRC 2022) (challenge)
- **Decision:** include
- **Provisional entry:** `real-robot-challenge-2022`
- **Dependability:** safety explicit; reliability indirect; robustness indirect; resilience explicit

## 109. The Cluttered Environment Picking Benchmark (CEPB) for Advanced Warehouse Automation: Evaluating the Perception, Planning, Control, and Grasping of Manipulation Systems

- **Authors / year:** Salvatore D’Avella, Matteo Bianchi, Ashok M. Sundaram, Carlo Alberto Avizzano, Máximo A. Roa, Paolo Tripicchio (2023-10-04)
- **Venue / DOI:** IEEE Robotics & Automation Magazine — https://doi.org/10.1109/MRA.2023.3310861
- **Benchmark:** Cluttered Environment Picking Benchmark (CEPB) (suite)
- **Decision:** include
- **Provisional entry:** `cepb`
- **Dependability:** safety absent; reliability indirect; robustness indirect; resilience indirect

## 110. World robot summit 2020 assembly challenge – summary of the competition and its outcomes

- **Authors / year:** Yasuyoshi Yokokohji, Yoshihiro Kawai, Mizuho Shibata, Yasumichi Aiyama, Shinya Kotosaka, et al. (2022-08-10)
- **Venue / DOI:** Advanced Robotics 36(22), 1174–1193 — https://doi.org/10.1080/01691864.2022.2101348
- **Benchmark:** World Robot Summit 2020 Assembly Challenge (competition)
- **Decision:** include
- **Provisional entry:** `world-robot-summit-2020-assembly`
- **Dependability:** safety explicit; reliability indirect; robustness explicit; resilience explicit

## 111. Task board for the World Robot Summit 2020

- **Authors / year:** Mizuho Shibata, Hiroki Dobashi, Wataru Uemura, Shinya Kotosaka, Yusuke Maeda, et al. (2022-10-10)
- **Venue / DOI:** Advanced Robotics 36(22), 1194–1212 — https://doi.org/10.1080/01691864.2022.2130711
- **Benchmark:** World Robot Summit 2020 task board (suite)
- **Decision:** include
- **Provisional entry:** `world-robot-summit-2020-task-board`
- **Dependability:** safety absent; reliability indirect; robustness indirect; resilience absent

## 112. Leonardo Drone Contest Autonomous Drone Competition: Overview, Results, and Lessons Learned from Politecnico di Milano Team

- **Authors / year:** Gabriele Roggi, Salvatore Meraglia, Marco Lovera (2023-06-13)
- **Venue / DOI:** Journal of Intelligent & Robotic Systems 108:23 — https://doi.org/10.1007/s10846-023-01855-w
- **Benchmark:** Leonardo Drone Contest (competition)
- **Decision:** include
- **Provisional entry:** `leonardo-drone-contest`
- **Dependability:** safety explicit; reliability indirect; robustness explicit; resilience indirect

## 113. Mission-Level Robustness with Rapidly-deployed, Autonomous Aerial Vehicles by Carnegie Mellon Team Tartan at MBZIRC 2020

- **Authors / year:** Anish Bhattacharya, Akshit Gandhi, Lukas Merkle, Rohan Tiwari, Karun Warrior, et al. (2022-03-16)
- **Venue / DOI:** Field Robotics 2, 172–200 — https://doi.org/10.55417/fr.2022007
- **Benchmark:** MBZIRC 2020 Challenge (competition)
- **Decision:** include
- **Provisional entry:** `mbzirc-2020-challenge`
- **Dependability:** safety explicit; reliability indirect; robustness explicit; resilience explicit

## 114. Robust Integration of Planning, Execution, Recovery and Testing to Win the RoboCup Logistics League

- **Authors / year:** David Beikircher, Marco De Bortoli, Leo Fürbaß, Thomas Kernbauer, Peter Kohout, et al. (2024-03-14)
- **Venue / DOI:** RoboCup 2023, LNCS 14140, 362–373 — https://doi.org/10.1007/978-3-031-55015-7_30
- **Benchmark:** RoboCup Logistics League 2023 (competition)
- **Decision:** include
- **Provisional entry:** `robocup-logistics-league-2023`
- **Dependability:** safety absent; reliability indirect; robustness indirect; resilience indirect

---

## Fourth sweep — targeted robots-or-drones-only supplement, 27 November 2026

The following records apply the reusable screening prompt in [`inclusion_prompt.md`](inclusion_prompt.md). The full machine-readable result is [`screening-results-2026-11-27.json`](screening-results-2026-11-27.json). Twenty-one papers are `include` and six are `borderline` because dependability evidence is proxy-only. Accepted papers have provisional `status: "candidate"` entries; borderline papers use `status: "borderline"` so they appear in the website's **Borderline / manual review** filter. New exclusions are appended to [`exclusions.md`](exclusions.md); duplicates and previously excluded papers are recorded in the JSON result rather than re-screened.

## 115. SafeLab: An Interactive High-Fidelity Benchmark for Embodied Safety in Scientific Robotics

- **Authors / year:** Bai et al. (2026)
- **Venue / DOI:** ICML 2026 / PMLR 306:5324-5347 — https://proceedings.mlr.press/v306/bai26e.html
- **Benchmark:** SafeLab (suite)
- **Decision:** include
- **Provisional entry:** `safelab`
- **Dependability:** safety explicit; reliability indirect; robustness proxy; resilience absent
- **Caveat:** Simulation benchmark with physical replay validation.

## 116. LIBERO-Safety: A Comprehensive Benchmark for Physical and Semantic Safety in Vision-Language-Action Models

- **Authors / year:** ECCV 2026 authors (2026)
- **Venue / DOI:** ECCV 2026 — https://doi.org/10.1007/978-3-032-37627-5_28
- **Benchmark:** LIBERO-Safety (suite)
- **Decision:** include
- **Provisional entry:** `libero-safety`
- **Dependability:** safety explicit; reliability indirect; robustness explicit; resilience absent

## 117. NavTrust: Benchmarking Trustworthiness for Embodied Navigation

- **Authors / year:** IROS 2026 authors (2026)
- **Venue / DOI:** IROS 2026 — https://doi.org/10.1109/iros61738.2026.11776802
- **Benchmark:** NavTrust (suite)
- **Decision:** include
- **Provisional entry:** `navtrust`
- **Dependability:** safety proxy; reliability indirect; robustness explicit; resilience absent
- **Caveat:** Project page: https://navtrust.github.io/

## 118. HA-VLN 2.0: An Open Benchmark and Leaderboard for Human-Aware Navigation in Discrete and Continuous Environments with Dynamic Multi-Human Interactions

- **Authors / year:** Yifei Dong et al. (2026)
- **Venue / DOI:** IROS 2026 — https://doi.org/10.1109/iros61738.2026.11777155
- **Benchmark:** HA-VLN 2.0 / HAPS 2.0 (suite)
- **Decision:** include
- **Provisional entry:** `ha-vln-2`
- **Dependability:** safety indirect; reliability indirect; robustness indirect; resilience absent
- **Caveat:** Repository: https://github.com/UWMILab/HA-VLN

## 119. Follow-Bench: A Unified Simulation Benchmark for Socially-Aware Robot Person Following

- **Authors / year:** Hanjing Ye et al. (2026)
- **Venue / DOI:** IEEE T-ASE 2026 — https://doi.org/10.1109/tase.2026.3757588
- **Benchmark:** Follow-Bench (suite)
- **Decision:** include
- **Provisional entry:** `follow-bench`
- **Dependability:** safety indirect; reliability indirect; robustness indirect; resilience absent

## 120. NIABench: Assistance Without Interruption

- **Authors / year:** IROS 2026 authors (2026)
- **Venue / DOI:** IROS 2026 — https://doi.org/10.1109/iros61738.2026.11777120
- **Benchmark:** NIABench (suite)
- **Decision:** include
- **Provisional entry:** `niabench`
- **Dependability:** safety proxy; reliability indirect; robustness proxy; resilience absent
- **Caveat:** Project: https://renytek13.github.io/assistance-without-interruption/

## 121. REALM: A Real-to-Sim Validated Benchmark for Generalization in Robotic Manipulation

- **Authors / year:** RA-L 2026 authors (2026)
- **Venue / DOI:** IEEE Robotics and Automation Letters — https://doi.org/10.1109/lra.2026.3692088
- **Benchmark:** REALM (suite)
- **Decision:** include
- **Provisional entry:** `realm`
- **Dependability:** safety absent; reliability indirect; robustness explicit; resilience absent

## 122. THE COLOSSEUM: A Benchmark for Evaluating Generalization for Robotic Manipulation

- **Authors / year:** RSS 2024 authors (2024)
- **Venue / DOI:** RSS 2024 — https://doi.org/10.15607/rss.2024.xx.133
- **Benchmark:** COLOSSEUM (suite)
- **Decision:** include
- **Provisional entry:** `colosseum`
- **Dependability:** safety absent; reliability indirect; robustness explicit; resilience absent

## 123. IndoorUAV: Benchmarking Vision-Language UAV Navigation in Continuous Indoor Environments

- **Authors / year:** Xu Liu, Yu Liu, Hanshuo Qiu, Yang Qirong, Zhouhui Lian (2026-06-23)
- **Venue / DOI:** AAAI 2026 — https://doi.org/10.1609/aaai.v40i28.39562
- **Benchmark:** IndoorUAV (suite)
- **Decision:** include
- **Provisional entry:** `indooruav`
- **Dependability:** safety absent; reliability indirect; robustness indirect; resilience absent
- **Caveat:** No direct collision/safety metric found.

## 124. CognitiveDrone: A VLA Model and Evaluation Benchmark for Real-Time Cognitive Task Solving and Reasoning in UAVs

- **Authors / year:** Artem Lykov et al. (2026)
- **Venue / DOI:** IROS 2026 — https://doi.org/10.1109/iros61738.2026.11777558
- **Benchmark:** CognitiveDroneBench (suite)
- **Decision:** include
- **Provisional entry:** `cognitivedrone`
- **Dependability:** safety absent; reliability indirect; robustness proxy; resilience absent

## 125. Benchmarking Multi-Object Grasping

- **Authors / year:** Tianze Chen et al. (2025-08-04)
- **Venue / DOI:** IEEE Robotics and Automation Letters 10(9), 9510-9517 — https://doi.org/10.1109/lra.2025.3595043
- **Benchmark:** Multi-Object Grasping benchmark (suite)
- **Decision:** include
- **Provisional entry:** `multi-object-grasping`
- **Dependability:** safety absent; reliability indirect; robustness proxy; resilience absent

## 126. Benchmarking Dynamic Balancing Controllers for Humanoid Robots

- **Authors / year:** Juan A. Castano et al. (2022-10-19)
- **Venue / DOI:** Robotics 11(5), 114 — https://doi.org/10.3390/robotics11050114
- **Benchmark:** Dynamic balancing benchmark (suite)
- **Decision:** include
- **Provisional entry:** `dynamic-balancing-humanoid`
- **Dependability:** safety proxy; reliability indirect; robustness explicit; resilience indirect

## 127. Benchmarking local motion planners for navigation of mobile manipulators

- **Authors / year:** Sevag Tafnakaji et al. (2023)
- **Venue / DOI:** IEEE SII 2023 — https://doi.org/10.1109/sii55687.2023.10039133
- **Benchmark:** Local motion planner benchmark (suite)
- **Decision:** include
- **Provisional entry:** `mobile-manipulator-planner-benchmark`
- **Dependability:** safety indirect; reliability indirect; robustness indirect; resilience absent

## 128. Demonstrating HumanTHOR: A Simulation Platform and Benchmark for Human-Robot Collaboration in a Shared Workspace

- **Authors / year:** Chenxu Wang, Boyuan Du, Jiaxin Xu, Peiyan Li, Di Guo, Huaping Liu (2024-06)
- **Venue / DOI:** RSS 2024 — https://doi.org/10.15607/rss.2024.xx.029
- **Benchmark:** HumanTHOR HRC benchmark (suite)
- **Decision:** include
- **Provisional entry:** `humanthor`
- **Dependability:** safety absent; reliability indirect; robustness proxy; resilience absent

## 129. BTPG: A Platform and Benchmark for Behavior Tree Planning in Everyday Service Robots

- **Authors / year:** Xinglin Chen et al. (2025-09)
- **Venue / DOI:** IJCAI 2025 — https://doi.org/10.24963/ijcai.2025/969
- **Benchmark:** BTPG (suite)
- **Decision:** include
- **Provisional entry:** `btpg`
- **Dependability:** safety absent; reliability indirect; robustness explicit; resilience absent

## 130. Tactile Gym 2.0: Sim-to-Real Deep Reinforcement Learning for Comparing Low-cost High-Resolution Robot Touch

- **Authors / year:** Yijiong Lin, John Lloyd, Alex Church, Nathan F. Lepora (2022-08-01)
- **Venue / DOI:** IEEE Robotics and Automation Letters 7(4) — https://doi.org/10.1109/lra.2022.3195195
- **Benchmark:** Tactile Gym 2.0 (suite)
- **Decision:** include
- **Provisional entry:** `tactile-gym-2`
- **Dependability:** safety absent; reliability indirect; robustness indirect; resilience absent

## 131. VLABench: A Large-Scale Benchmark for Language-Conditioned Robotics Manipulation with Long-Horizon Reasoning Tasks

- **Authors / year:** Shiduo Zhang et al. (2025)
- **Venue / DOI:** ICCV 2025 — https://doi.org/10.1109/iccv51701.2025.01037
- **Benchmark:** VLABench (suite)
- **Decision:** include
- **Provisional entry:** `vlabench`
- **Dependability:** safety absent; reliability indirect; robustness proxy; resilience absent

## 132. Real Garment Benchmark (RGBench): A Comprehensive Benchmark for Robotic Garment Manipulation Featuring a High-Fidelity Scalable Simulator

- **Authors / year:** Wenlong Hu et al. (2026-03-14)
- **Venue / DOI:** AAAI 2026 — https://doi.org/10.1609/aaai.v40i22.38894
- **Benchmark:** RGBench (suite)
- **Decision:** include
- **Provisional entry:** `rgbench-garment`
- **Dependability:** safety absent; reliability proxy; robustness explicit; resilience absent

## 133. FetchBench: A Simulation Benchmark for Robot Fetching

- **Authors / year:** Beining Han, Meenal Parakh, Derek Geng, Jack A. Defay, Gan Luyang, Jia Deng (2025)
- **Venue / DOI:** CoRL 2024 / PMLR 270:3053-3071 — https://proceedings.mlr.press/v270/han25a.html
- **Benchmark:** FetchBench (suite)
- **Decision:** include
- **Provisional entry:** `fetchbench`
- **Dependability:** safety indirect; reliability indirect; robustness indirect; resilience absent

## 134. RoboBPP: Benchmarking Robotic Online Bin Packing with Physics-based Simulation

- **Authors / year:** Zhoufeng Wang, Hang Zhao, Juzhan Xu, Shishun Zhang, Ruizhen Hu, Chenyang Zhu, Zecui Zeng, Weiyan Zhu, Zeyu Xiong, Haibin Yu, Kai Xu (2026-11-09)
- **Venue / DOI:** International Journal of Robotics Research (accepted 2026) — https://robot-bin-packing-benchmark.github.io/
- **Benchmark:** RoboBPP (suite)
- **Decision:** include
- **Provisional entry:** `robobpp`
- **Dependability:** safety explicit; reliability indirect; robustness explicit; resilience absent
- **Caveat:** Acceptance evidence is from the official benchmark site rather than a final publisher record.

## 135. The DroneHub: a multi-environment testbed for sustainability robotics

- **Authors / year:** Yusuf Furkan Kaya, David Häusermann, Pham Huy Nguyen, Lachlan Orr, Mirko Kovač (2026-01-12)
- **Venue / DOI:** npj Robotics 4, article 9 — https://doi.org/10.1038/s44182-025-00054-z
- **Benchmark:** DroneHub (suite)
- **Decision:** include
- **Provisional entry:** `dronehub`
- **Dependability:** safety explicit; reliability proxy; robustness indirect; resilience absent

## 136. MQE: Unleashing the Power of Interaction with Multi-agent Quadruped Environment

- **Authors / year:** Ziyan Xiong, Bo Chen, Shiyu Huang, Wei-Wei Tu, Zhaofeng He, Yang Gao (2024-10-14)
- **Venue / DOI:** IROS 2024, pp. 5918-5924 — https://doi.org/10.1109/iros58592.2024.10801682
- **Benchmark:** MQE (suite)
- **Decision:** borderline
- **Provisional entry:** `mqe`
- **Dependability:** safety proxy; reliability proxy; robustness proxy; resilience absent
- **Caveat:** proxy-only; manual review required

## 137. Memory, Benchmark & Robots: A Benchmark for Solving Complex Tasks with Reinforcement Learning

- **Authors / year:** Egor Cherepanov, Nikita Kachaev, Alexey K. Kovalev, Aleksandr I. Panov (2026-04-20)
- **Venue / DOI:** ICLR 2026 — https://proceedings.iclr.cc/paper_files/paper/2026/hash/1088fffae5f2aa8c8324e4f45f62248d-Abstract-Conference.html
- **Benchmark:** MIKASA / MIKASA-Robo (suite)
- **Decision:** borderline
- **Provisional entry:** `mikasa`
- **Dependability:** safety absent; reliability proxy; robustness proxy; resilience absent
- **Caveat:** proxy-only; manual review required

## 138. KlaskTron-IL: A Contact-Rich Adversarial Imitation Learning Benchmark with a Validated Sim-to-Real Bridge

- **Authors / year:** Nicklas Sohm, Aswin Ramachandran, Raffaello D’Andrea (2026-11-02)
- **Venue / DOI:** CoRL 2026 (accepted; published proceedings not yet confirmed) — https://arxiv.org/abs/2611.03091
- **Benchmark:** KlaskTron-IL (suite)
- **Decision:** borderline
- **Provisional entry:** `klasktron-il`
- **Dependability:** safety proxy; reliability proxy; robustness proxy; resilience proxy
- **Caveat:** proxy-only; manual review required

## 139. LIBERO-PeRM: Benchmarking Personalized Robotic Manipulation

- **Authors / year:** Zhixu Li, Keqian Tang, Litian Gong, Jingyu Yao, Wenqian Zhang, Tianze Xu, Zehao Wang, Yuping Wang, Junge Zhang, Jiachen Li (2026-09-25)
- **Venue / DOI:** NeurIPS 2026 Evaluations and Datasets Track — https://neurips.cc/virtual/2026/poster/139040
- **Benchmark:** LIBERO-PeRM (suite)
- **Decision:** borderline
- **Provisional entry:** `libero-perm`
- **Dependability:** safety absent; reliability proxy; robustness proxy; resilience absent
- **Caveat:** proxy-only; manual review required

## 140. Human-centered Benchmarking for Socially-compliant Robot Navigation

- **Authors / year:** Iaroslav Okunevich, Vincent Hilaire, Stéphane Galland, Olivier Lamotte, Liubov Shilova, Yassine Ruichek, Zhi Yan (2023-09-04)
- **Venue / DOI:** ECMR 2023 — https://doi.org/10.1109/ecmr59166.2023.10256378
- **Benchmark:** Human-centered social navigation benchmark (suite)
- **Decision:** borderline
- **Provisional entry:** `human-centered-social-nav`
- **Dependability:** safety proxy; reliability proxy; robustness proxy; resilience absent
- **Caveat:** proxy-only; manual review required

## 141. Evolution Gym: A Large-Scale Benchmark for Evolving Soft Robots

- **Authors / year:** Jagdeep Bhatia, Holly Jackson, Yunsheng Tian, Jie Xu, Wojciech Matusik (2021-12-06)
- **Venue / DOI:** NeurIPS 2021 — https://proceedings.neurips.cc/paper/2021/hash/118921efba23fc329e6560b27861f0c2-Abstract.html
- **Benchmark:** Evolution Gym (suite)
- **Decision:** borderline
- **Provisional entry:** `evolution-gym`
- **Dependability:** safety absent; reliability proxy; robustness proxy; resilience absent
- **Caveat:** proxy-only; manual review required
