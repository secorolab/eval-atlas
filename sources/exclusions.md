# Excluded papers audit log

Append-only record of papers that were searched, screened, and rejected. Records are proposed by the
LLM screening prompt in [`inclusion_prompt.md`](inclusion_prompt.md) and should be reviewed before being
pasted here. Do not overwrite earlier decisions; if a decision changes, append a superseding note with its
date and reason.

This file is separate from `candidates.md` so that raw search leads, catalogued candidates, and rejected
papers remain distinguishable. Nothing here is added to `../references.bib` or `../sections/`. Records with
`Decision: exclude` are embedded in the generated website's catalogue so the exclusion reasons remain visible.

## Template

```markdown
## <paper title>

- **Authors / year:**
- **URL / DOI:**
- **Found via:** web_search | find_benchmarks.py | both
- **Query / source:**
- **Decision:** exclude
- **Failed gate:** scope | peer_reviewed | recency | reusable_benchmark | dependability
- **Reason:**
- **Evidence / quote:**
- **Screened:** YYYY-MM-DD
- **Notes:**
```

## Records

## Safety2Drive: Safety-Critical Scenario Benchmark for the Evaluation of Autonomous Driving

- **Authors / year:** Jingzheng Li, Tiancheng Wang, Xingyu Peng, Jiacheng Chen, Zhijun Chen, Bing Li, Xianglong Liu (2025)
- **URL / DOI:** https://arxiv.org/abs/2505.13872
- **Found via:** web_search
- **Query / source:** 2024 2025 autonomous driving safety-critical scenario benchmark peer-reviewed collision reliability robustness leaderboard
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted or published peer-reviewed venue could be verified.
- **Evidence / quote:** Crossref bibliographic search found no exact peer-reviewed match; OpenAlex classifies the work as a preprint; only arXiv 2505.13872 and DOI 10.48550/arXiv.2505.13872 were found.
- **Screened:** 2026-11-20
- **Notes:** Different named benchmark from the accepted TIP SSAD paper; not treated as a materially revised edition.

## NavSafe-∞: Benchmarking Closed-Loop Driving Safety in Photorealistic Environments

- **Authors / year:** Yuxin Bao, Hongwei Ruan, Luobin Wang, Seth Z. Zhao, Ziyang Leng, Zihan Zhang, Yu Zeng, Rowan McAllister, Henrik Christensen, Bolei Zhou (2026)
- **URL / DOI:** https://arxiv.org/abs/2609.26618
- **Found via:** web_search
- **Query / source:** 2025 robot challenge competition peer-reviewed benchmark safety robustness collision leaderboard proceedings
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** Accepted only at a non-archival workshop with no published proceedings.
- **Evidence / quote:** Workshop site states “Review was double-blind and the workshop was non-archival” and “Accepted contributions will not appear in the CoRL or PMLR proceedings.”
- **Screened:** 2026-11-20
- **Notes:** Strong benchmark and dependability evidence, but the hard gate fails.

## From Words to Collisions: LLM-Guided Evaluation and Adversarial Generation of Safety-Critical Driving Scenarios

- **Authors / year:** Yuan Gao, Mattia Piccinini, Korbinian Moller, Amr Alanwar, Johannes Betz (2025)
- **URL / DOI:** https://doi.org/10.1109/ITSC60802.2025.11423486
- **Found via:** web_search
- **Query / source:** 2024 2025 autonomous driving safety-critical scenario benchmark peer-reviewed collision reliability robustness leaderboard
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Accepted and recent, but the contribution is a method/tool framework rather than a distinct reusable benchmark.
- **Evidence / quote:** Code and scenarios are released, but no benchmark name, leaderboard, standardized task suite or external comparison protocol was verified.
- **Screened:** 2026-11-20
- **Notes:** Explicit collision evaluation does not override the reusable-benchmark gate.

## Benchmarking Obstacle-Conditioned Safety in Household Robot Navigation

- **Authors / year:** Hyunwoong Bae, Jisu Han, Jiyeon Choi, Dohoon Kim, Taesup Moon (2026)
- **URL / DOI:** https://arxiv.org/abs/2610.34674
- **Found via:** web_search
- **Query / source:** 2024 2025 robot manipulation fault injection benchmark sensor degradation peer-reviewed safety robustness
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** arXiv-only paper; recency is met only by the posting date.
- **Evidence / quote:** arXiv metadata has no journal-ref or DOI; the project page cites only eprint 2610.34674.
- **Screened:** 2026-11-20
- **Notes:** OSMA-Bench protocol evidence was strong but not used after Gate 1 failure.

## ResponsibleRobotBench: Benchmarking Responsible Robot Manipulation using Multi-modal Large Language Models

- **Authors / year:** Lei Zhang, Ju Dong, Kaixin Bai, Minheng Ni, Zoltán-Csaba Márton, Zhaopeng Chen, Jianwei Zhang, Yu Fu (2025/2026)
- **URL / DOI:** https://arxiv.org/abs/2512.04308
- **Found via:** web_search
- **Query / source:** 2024 2025 robot manipulation fault injection benchmark sensor degradation peer-reviewed safety robustness
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No verified peer-reviewed acceptance; recency is met only by arXiv versions.
- **Evidence / quote:** arXiv metadata has no journal-ref or DOI; the comment says only “Revised manuscript”.
- **Screened:** 2026-11-20
- **Notes:** v1 and v2 titles and author lists differ; resolve the version before any downstream use.

## A Method for Assessing the Reliability of the Pepper Robot in Handling Office Documents: A Case Study

- **Authors / year:** Marius Misaroș, Ovidiu Petru Stan, Szilárd Enyedi, Anca Stan, Ionuț Donca, Liviu Cristian Miclea (2024)
- **URL / DOI:** https://doi.org/10.3390/biomimetics9090558
- **Found via:** web_search
- **Query / source:** 2024 2025 mobile robot reliability benchmark repeated trials field failures peer-reviewed
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Strong reliability evidence but no reusable benchmark, challenge or competition.
- **Evidence / quote:** The conclusion says the method can be applied to any system, but the paper is framed as an RBD and component-analysis case study for one Pepper robot.
- **Screened:** 2026-11-20
- **Notes:** Reliability estimates rely heavily on component MTBF and modeling rather than repeated end-to-end robot trials.

## Decentralized Multi-Robot Task Allocation Under Degraded Communication: A Benchmark of Performance, Reliability, and Computation

- **Authors / year:** James Lott, Vahraz Honary (2026)
- **URL / DOI:** https://arxiv.org/abs/2609.13711
- **Found via:** find_benchmarks.py
- **Query / source:** robot benchmark safety robustness reliability resilience
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted or published peer-reviewed venue could be verified.
- **Evidence / quote:** arXiv posted 12 September 2026; no journal-ref, proceedings record or DOI was found.
- **Screened:** 2026-11-20
- **Notes:** Strong reliability and robustness evidence; would be include-worthy if peer-reviewed.

## The RoboSense Challenge: Sense Anything, Navigate Anywhere, Adapt Across Platforms

- **Authors / year:** Lingdong Kong et al. (2026)
- **URL / DOI:** https://arxiv.org/abs/2601.05014
- **Found via:** find_benchmarks.py
- **Query / source:** robot challenge competition leaderboard collision safety benchmark
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** Acceptance of the exact challenge report could not be verified.
- **Evidence / quote:** An official challenge website and IROS digest were found, but no proceedings DOI or publisher record for the report exists.
- **Screened:** 2026-11-20
- **Notes:** IROS challenge presence does not establish peer-reviewed publication of the report.

## RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies

- **Authors / year:** Tianxing Chen et al. (2026)
- **URL / DOI:** https://arxiv.org/abs/2607.04434
- **Found via:** find_benchmarks.py
- **Query / source:** robot fault injection benchmark sensor degradation manipulation
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No verified peer-reviewed acceptance.
- **Evidence / quote:** arXiv metadata and the project page provide no proceedings or DOI; the citation remains an eprint.
- **Screened:** 2026-11-20
- **Notes:** Would be include-worthy if a peer-reviewed version appears.

## A Remote Sim2real Aerial Competition: Fostering Reproducibility and Solutions' Diversity in Robotics Challenges

- **Authors / year:** Spencer Teetaert et al. (2023)
- **URL / DOI:** https://arxiv.org/abs/2308.16743
- **Found via:** find_benchmarks.py
- **Query / source:** robot resilience benchmark disturbance recovery autonomous
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** Acceptance of the exact title and authorship could not be verified.
- **Evidence / quote:** A renamed companion RAM 2025 paper has a different title and nine authors; DOI 10.1109/MRA.2025.3527291 is not assigned to this arXiv record.
- **Screened:** 2026-11-20
- **Notes:** Revisit if the renamed companion is accepted as equivalent.

## OrchardBench: A Physically-Grounded, GPU-Parallel Apple-Orchard Simulation Benchmark for Agricultural Robotics

- **Authors / year:** Humphrey Munn (2026)
- **URL / DOI:** https://arxiv.org/abs/2607.06337
- **Found via:** find_benchmarks.py
- **Query / source:** robot benchmark safety robustness reliability resilience
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted or published peer-reviewed venue could be verified.
- **Evidence / quote:** arXiv 2607.06337 only; no proceedings record or DOI was found.
- **Screened:** 2026-11-20
- **Notes:** Plant-damage metric and domain randomization are protocol-level but not used after Gate 1 failure.

## RACER: Rich Language-Guided Failure Recovery Policies for Imitation Learning

- **Authors / year:** Yinpei Dai, Jayjun Lee, Nima Fazeli, Joyce Chai (2025)
- **URL / DOI:** https://doi.org/10.1109/ICRA55743.2025.11127799
- **Found via:** find_benchmarks.py
- **Query / source:** robot failure recovery benchmark repeated trials restoration
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Method paper using an existing benchmark, not a new reusable benchmark.
- **Evidence / quote:** The paper states “We choose RLbench as our benchmark for simulated experiments”; the goal-change setting uses four tasks by twenty-five variations and is tied to the proposed method.
- **Screened:** 2026-11-20
- **Notes:** Robustness and recovery evidence is strong but tied to method evaluation.

## SPARK: Safe Protective and Assistive Robot Kit

- **Authors / year:** Yifan Sun, Rui Chen, Kai S. Yun, Yikuan Fang, Sebin Jung, Feihan Li, Bowei Li, Weiye Zhao, Changliu Liu (2025)
- **URL / DOI:** https://arxiv.org/abs/2502.03132
- **Found via:** web_search
- **Query / source:** humanoid robot safety benchmark peer-reviewed
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted or published peer-reviewed venue could be verified for the exact paper.
- **Evidence / quote:** arXiv metadata has journal_ref None and DOI None; OpenAlex classifies the exact work as a preprint.
- **Screened:** 2026-11-20
- **Notes:** The benchmark is relevant to humanoid safety, but arXiv-only papers are excluded until acceptance is independently verified.

## UAVBench

- **Authors / year:** Mohamed Amine Ferrag, Abderrahmane Lakas, Merouane Debbah (2026)
- **URL / DOI:** https://doi.org/10.1109/ojvt.2026.3721777
- **Found via:** both
- **Query / source:** drone UAV benchmark challenge collision safety peer-reviewed
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Peer-reviewed and recent, but the evaluated artefact is an MCQ reasoning benchmark, not a reusable robot-execution protocol.
- **Evidence / quote:** Abstract: 'UAVBench_MCQ ... 50,000 multiple-choice questions'; evaluation metrics are Accuracy, Mean Accuracy, Standard Deviation and Balanced Style Score.
- **Screened:** 2026-11-20
- **Notes:** Safety labels and fault tuples exist in the dataset schema but are not executed by a UAV.

## AirCopBench

- **Authors / year:** Jirong Zha, Yuxuan Fan, Tianyu Zhang et al. (2026)
- **URL / DOI:** https://doi.org/10.1609/aaai.v40i2.37126
- **Found via:** both
- **Query / source:** drone UAV benchmark challenge collision safety peer-reviewed
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** The benchmark evaluates multi-view VQA reasoning; no robot execution protocol or complete drone mission outcome is defined.
- **Evidence / quote:** §2.1–2.2 inject Gaussian/salt-and-pepper/impulse/Poisson noise and partial image masking; evaluation is over VQA questions.
- **Screened:** 2026-11-20
- **Notes:** Robustness is perception-level only.

## Robust Multi-Drone Multi-Target Tracking

- **Authors / year:** Zhihao Liu, Yuanyuan Shang, Timing Li et al. (2023)
- **URL / DOI:** https://doi.org/10.1109/TMM.2023.3234822
- **Found via:** web_search
- **Query / source:** multi-drone tracking benchmark robustness occlusion
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Component-level tracking under occlusion is not a complete robot task benchmark.
- **Evidence / quote:** Publisher abstract lists sequence/frame/identity/box counts and evaluates cross-view association; no robot-level trial, failure or recovery outcome is reported.
- **Screened:** 2026-11-20
- **Notes:** Robustness evidence is perception-level only.

## A Novel Obstacle Detection and Avoidance Dataset for Drones

- **Authors / year:** Julien Dupeyroux et al. (2022)
- **URL / DOI:** https://doi.org/10.1145/3522784.3522786
- **Found via:** web_search
- **Query / source:** drone obstacle avoidance dataset benchmark
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** A reusable sensing dataset, but not a robot benchmark protocol with complete task execution.
- **Evidence / quote:** Publisher abstract reports >1,350 sequences in four conditions and says the data are intended for benchmarking detection/avoidance; no closed-loop success/failure protocol is specified.
- **Screened:** 2026-11-20
- **Notes:** Workshop publication gate passes.

## Hybrid fixed/flapping-wing aerial robot benchmark

- **Authors / year:** Diego B. Gayango et al. (2023)
- **URL / DOI:** https://doi.org/10.1109/LRA.2023.3280753
- **Found via:** find_benchmarks.py
- **Query / source:** aerial robot benchmark reliability repeated trials
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Method/platform evaluation with indirect dependability evidence only.
- **Evidence / quote:** Publisher abstract describes benchmark comparison of fixed-wing and flapping-wing modes on one prototype; human-interaction safety is discussed qualitatively, not quantified.
- **Screened:** 2026-11-20
- **Notes:** No general benchmark suite or external comparison protocol was verified.

## EntoBench

- **Authors / year:** D. Ozturk, N. Cebry, A. Cui et al. (2025)
- **URL / DOI:** https://doi.org/10.1109/IISWC66894.2025.00034
- **Found via:** find_benchmarks.py
- **Query / source:** robot benchmark safety robustness reliability resilience
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Hardware/kernel benchmark, not a robot service benchmark.
- **Evidence / quote:** Publisher abstract reports float/double/fixed-point configurations, GPIO timing, current sensing and >400 runs across Cortex boards; no robot task outcome is evaluated.
- **Screened:** 2026-11-20
- **Notes:** 

## RoCo Challenge at AAAI 2026: Benchmarking Robotic Collaborative Manipulation for Assembly Towards Industrial Automation

- **Authors / year:** Haichao Liu et al. (2026)
- **URL / DOI:** https://arxiv.org/abs/2603.15469
- **Found via:** both
- **Query / source:** robot safety benchmark challenge peer-reviewed
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted or published peer-reviewed venue could be verified.
- **Evidence / quote:** OpenAlex classifies the exact work as a preprint; no proceedings DOI beyond the arXiv DOI was found.
- **Screened:** 2026-11-20
- **Notes:** Challenge report has scoring and recovery-from-failure data, but acceptance of this report is not verified.

## Nine Trials to Recover: A Reproducible Benchmark for Repertoire-Free Soft-Robot Damage Adaptation

- **Authors / year:** Siyuan Zhang et al. (2026)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2610.07616
- **Found via:** both
- **Query / source:** robot safety benchmark challenge peer-reviewed
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted or published peer-reviewed venue could be verified.
- **Evidence / quote:** OpenAlex classifies the exact work as a preprint; no journal-ref, DOI or proceedings record was found.
- **Screened:** 2026-11-20
- **Notes:** Strong repeated-damage-adaptation benchmark, but peer review is not verified.

## RoboJailBench: Benchmarking Adversarial Attacks and Defenses in Embodied Robotic Agents

- **Authors / year:** Doguhuan Yeke et al. (2026)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2605.19328
- **Found via:** both
- **Query / source:** robot safety benchmark challenge peer-reviewed
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted or published peer-reviewed venue could be verified.
- **Evidence / quote:** OpenAlex classifies the exact work as a preprint; no accepted venue record was found.
- **Screened:** 2026-11-20
- **Notes:** Relevant adversarial-attack benchmark, but peer review is not verified.

## EmbodiedGovBench: A Benchmark for Governance, Recovery, and Upgrade Safety in Embodied Agent Systems

- **Authors / year:** Xue Qin et al. (2026)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2604.11174
- **Found via:** both
- **Query / source:** robot safety benchmark challenge peer-reviewed
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted or published peer-reviewed venue could be verified.
- **Evidence / quote:** OpenAlex classifies the exact work as a preprint; no accepted venue record was found.
- **Screened:** 2026-11-20
- **Notes:** Relevant governance/recovery benchmark, but peer review is not verified.

## Generating Robot Constitutions & Benchmarks for Semantic Safety

- **Authors / year:** Pierre Sermanet et al. (2025)
- **URL / DOI:** https://arxiv.org/abs/2503.08663
- **Found via:** both
- **Query / source:** robot safety benchmark challenge peer-reviewed
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted or published peer-reviewed venue could be verified.
- **Evidence / quote:** arXiv metadata has no journal-ref; OpenAlex classifies the exact work as a preprint.
- **Screened:** 2026-11-20
- **Notes:** Also referred to internally as ASIMOV; no accepted venue was verified.

## Barkour: Benchmarking Animal-level Agility with Quadruped Robots

- **Authors / year:** Ken Caluwaerts et al. (2023)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2305.14654
- **Found via:** both
- **Query / source:** robot safety benchmark challenge peer-reviewed
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted or published peer-reviewed venue could be verified.
- **Evidence / quote:** OpenAlex classifies the exact work as a preprint; no proceedings or journal record was found.
- **Screened:** 2026-11-20
- **Notes:** Obstacle-course evidence is not used after the peer-review gate fails. Superseded for this rerun by the peer-reviewed IROS 2024 paper DOI 10.1109/IROS58592.2024.10801377.

## Attacking Autonomous Driving Agents with Adversarial Machine Learning

- **Authors / year:** Wong, Henry et al. (2025)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2511.14876
- **Found via:** find_benchmarks.py
- **Query / source:** robot challenge leaderboard collision safety benchmark
- **Decision:** exclude
- **Failed gate:** scope
- **Reason:** The evaluated systems are autonomous driving agents only.
- **Evidence / quote:** Abstract: 'To autonomously control vehicles, driving agents use outputs ...'; 'we evaluate attacks against autonomous driving systems'.
- **Screened:** 2026-11-20
- **Notes:** Scope gate is applied before peer review.

## Robustness evaluation of offline RL for robot control against action perturbations

- **Authors / year:** Shingo Ayabe et al. (2025)
- **URL / DOI:** https://doi.org/10.1177/17298806251360454
- **Found via:** web_search
- **Query / source:** legged robot benchmark perturbations falls robustness
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** An evaluation study over existing offline-RL tasks rather than a new reusable benchmark.
- **Evidence / quote:** Abstract: 'This study evaluates the robustness of existing offline learning methods using legged robots OpenAI Gym'; random/adversarial torque perturbations are injected into actions.
- **Screened:** 2026-11-20
- **Notes:** Dependability evidence is strong but tied to method evaluation.

## Benchmarking Whole-Body Controllers on the TALOS Humanoid Robot

- **Authors / year:** Noëlie Ramuzat et al. (2022)
- **URL / DOI:** https://doi.org/10.3389/frobt.2022.826491
- **Found via:** web_search
- **Query / source:** humanoid robot benchmark stability falls robustness
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Platform/controller comparison, not a reusable benchmark contribution.
- **Evidence / quote:** Abstract: 'This article presents a comparison of three control schemes applied on the commercially available TALOS humanoid robot'; outcomes are tracking accuracy, energy and compute time.
- **Screened:** 2026-11-20
- **Notes:** No defined external comparison protocol was verified.

## OCRTOC

- **Authors / year:** Ziyuan Liu et al. (2021)
- **URL / DOI:** https://doi.org/10.1109/lra.2021.3129136
- **Found via:** find_benchmarks.py
- **Query / source:** robot reliability benchmark repeated trials field
- **Decision:** exclude
- **Failed gate:** recency
- **Reason:** Published just outside the rolling recency window.
- **Evidence / quote:** OpenAlex publication_date is 2021-11-18; cutoff is 2021-11-20.
- **Screened:** 2026-11-20
- **Notes:** Otherwise a strong reusable real-robot benchmark; revisit only if the policy date changes.

## Aerial Gym – Isaac Gym Simulator for Aerial Robots

- **Authors / year:** Mihir Kulkarni, Theodor J. L. Forgaard, Kostas Alexis (2023)
- **URL / DOI:** https://imrclab.github.io/workshop-uav-sims-icra2023/papers/RS4UAVs_paper_12.pdf
- **Found via:** both
- **Query / source:** drone UAV benchmark challenge collision safety peer-reviewed
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Peer-reviewed workshop paper that evaluates simulator speed rather than defining a reusable robotic benchmark protocol.
- **Evidence / quote:** §VI benchmarks steps/second and rendered frames/second for 2^17 robots; no task, measurable robot outcome, comparison rules or reproduction protocol is defined.
- **Screened:** 2026-11-20
- **Notes:** Workshop acceptance and recency pass; Gate 3 failure is applied before dependability coding.

## BENCHMARKING MODEL PREDICTIVE CONTROL AND REINFORCEMENT LEARNING FOR LEGGED ROBOT LOCOMOTION

- **Authors / year:** Shivayogi Akki (2023)
- **URL / DOI:** https://doi.org/10.37099/mtu.dc.etdr/1677
- **Found via:** find_benchmarks.py
- **Query / source:** humanoid legged robot benchmark perturbation fall recovery
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted or published peer-reviewed venue could be verified; the publication record is a dissertation.
- **Evidence / quote:** Crossref: type=dissertation; title matches exactly; publisher=Michigan Technological University; author=Shivayogi Akki.
- **Screened:** 2026-11-20
- **Notes:** Peer-review failure is applied before later gates.

## Benchmarking the Full-Order Model Optimization Based Imitation in the Humanoid Robot Reinforcement Learning Walk

- **Authors / year:** Ekaterina Chaikovskaya, Inna Minashina, Vladimir Litvinenko, Egor Davydenko, Dmitry Makarov, Yulia Danik, Roman Gorbachev (2023)
- **URL / DOI:** https://doi.org/10.1109/icar58858.2023.10406818
- **Found via:** find_benchmarks.py
- **Query / source:** humanoid legged robot benchmark perturbation fall recovery
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** The paper benchmarks its own three locomotion policies but does not define a reusable evaluation setting for other systems or methods.
- **Evidence / quote:** §I frames the work as evaluating imitation reward and comparing resulting gaits; §III-B applies pushes to the three resulting policies and records falls/recoveries only for that internal comparison.
- **Screened:** 2026-11-20
- **Notes:** Peer review and recency pass; Gate 3 failure is applied before dependability coding.

## Benchmarking Reinforcement Learning for Safe Robotics: Constraints, Robustness and Transfer

- **Authors / year:** Zhaocong Yuan (2022)
- **URL / DOI:** https://openalex.org/W7132880378
- **Found via:** find_benchmarks.py
- **Query / source:** robot benchmark safety robustness reliability resilience
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted or published peer-reviewed venue could be verified; the publication record is a dissertation.
- **Evidence / quote:** OpenAlex classifies the exact work as a dissertation from the University of Toronto; the thesis PDF states 'A thesis submitted in conformity with the requirements for the degree of Master of Applied Science'.
- **Screened:** 2026-11-20
- **Notes:** Peer-review failure is applied before later gates.

## Benchmarking Off-The-Shelf Solutions to Robotic Assembly Tasks

- **Authors / year:** Wenzhao Lian et al. (2021)
- **URL / DOI:** https://doi.org/10.1109/iros51168.2021.9636586
- **Found via:** find_benchmarks.py
- **Query / source:** robot competition challenge safety reliability scoring
- **Decision:** exclude
- **Failed gate:** recency
- **Reason:** Peer-reviewed IROS 2021 paper published before the rolling recency window.
- **Evidence / quote:** Crossref/IEEE metadata gives publication date 2021-09-27; cutoff is 2021-11-20.
- **Screened:** 2026-11-20
- **Notes:** Recency failure is applied before later gates.

## Research Challenges and Progress in Robotic Grasping and Manipulation Competitions

- **Authors / year:** Yu Sun, Joe Falco, Máximo A. Roa, Berk Calli (2021)
- **URL / DOI:** https://doi.org/10.1109/lra.2021.3129134
- **Found via:** find_benchmarks.py
- **Query / source:** robot competition challenge safety reliability scoring
- **Decision:** exclude
- **Failed gate:** recency
- **Reason:** Published two days before the rolling recency window, despite the April 2022 issue assignment.
- **Evidence / quote:** IEEE RA-L PDF header: 'Date of publication November 18, 2021'; OpenAlex publication_date is 2021-11-18; cutoff is 2021-11-20.
- **Screened:** 2026-11-20
- **Notes:** Boundary case: otherwise a relevant peer-reviewed competition/benchmark paper.

## Adversarial Stress Testing of SPARK Humanoid Safety Filters

- **Authors / year:** Saurav Ghosh, Abdou Sow, Luke Zhang (2026)
- **URL / DOI:** https://arxiv.org/abs/2605.19009
- **Found via:** both
- **Query / source:** humanoid legged robot benchmark perturbation fall recovery
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted or published peer-reviewed venue could be verified for the exact paper.
- **Evidence / quote:** arXiv metadata has no journal_ref and no DOI; arXiv HTML states 'This manuscript is a preprint and has not been peer reviewed'; OpenAlex/SSRN records are preprints.
- **Screened:** 2026-11-20
- **Notes:** Peer-review failure is applied before the other gates; this is distinct from the earlier SPARK kit preprint.

## A ROS2 Benchmarking Framework for Hierarchical Control Strategies in Mobile Robots for Mediterranean Greenhouses

- **Authors / year:** Fernando Cañadas-Aránega et al. (2026)
- **URL / DOI:** https://arxiv.org/abs/2602.15162
- **Found via:** find_benchmarks.py
- **Query / source:** robot benchmark safety robustness reliability resilience / arXiv:2602.15162
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted venue could be verified for this arXiv-only paper.
- **Evidence / quote:** arXiv API: no journal_ref, no DOI, comment is only '53 pages'; no publisher or proceedings record found.
- **Screened:** 2026-11-20
- **Notes:** Scope gate passed; later gates not screened in gate order.

## AssemblyGrid v1: A Benchmark for Multi-Robot Production with Temporary Coalitions, Local Information, and Geometric Constraints

- **Authors / year:** Fouad Bahrpeyma et al. (2026)
- **URL / DOI:** https://arxiv.org/abs/2609.16075
- **Found via:** find_benchmarks.py
- **Query / source:** robot benchmark safety robustness reliability resilience / arXiv:2609.16075
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted venue could be verified; the Zenodo DOI covers benchmark materials, not a peer-reviewed paper record.
- **Evidence / quote:** arXiv API: empty journal_ref; comment mentions only materials and a Zenodo DOI; OpenAlex type is preprint.
- **Screened:** 2026-11-20
- **Notes:** Scope gate passed; later gates not screened in gate order.

## AstroBench: Benchmarking Free-Floating Capture and Space Robotic Manipulation

- **Authors / year:** Zizhe Wang et al. (2026)
- **URL / DOI:** https://arxiv.org/abs/2610.31064
- **Found via:** find_benchmarks.py
- **Query / source:** robot benchmark safety robustness reliability resilience / arXiv:2610.31064
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted venue could be verified for this arXiv-only paper.
- **Evidence / quote:** arXiv API: empty journal_ref; comment only page counts and project URLs; OpenAlex type preprint.
- **Screened:** 2026-11-20
- **Notes:** Scope gate passed; later gates not screened in gate order.

## BiDex-100: A Comprehensive Benchmark for Bimanual Dexterous Manipulation Across 100+ Simulation Tasks

- **Authors / year:** Yong Wang et al. (2026)
- **URL / DOI:** https://arxiv.org/abs/2610.25459
- **Found via:** find_benchmarks.py
- **Query / source:** robot benchmark safety robustness reliability resilience / arXiv:2610.25459
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted venue could be verified for this arXiv-only paper.
- **Evidence / quote:** arXiv API: empty journal_ref and no comment; OpenAlex type is preprint with an arXiv DOI only.
- **Screened:** 2026-11-20
- **Notes:** Scope gate passed; later gates not screened in gate order.

## CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation

- **Authors / year:** Max Fu et al. (2026)
- **URL / DOI:** https://arxiv.org/abs/2603.22435
- **Found via:** find_benchmarks.py
- **Query / source:** robot benchmark safety robustness reliability resilience / arXiv:2603.22435
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted venue could be verified for this arXiv-only paper.
- **Evidence / quote:** arXiv API: empty journal_ref and no comment; OpenAlex type preprint with arXiv DOI only.
- **Screened:** 2026-11-20
- **Notes:** Scope gate passed; later gates not screened in gate order.

## ContactBench 1.0: A Benchmark for Everyday Contact-Rich Robotic Manipulation

- **Authors / year:** Jingyi Xiang et al. (2026)
- **URL / DOI:** https://arxiv.org/abs/2610.24512
- **Found via:** find_benchmarks.py
- **Query / source:** robot benchmark safety robustness reliability resilience / arXiv:2610.24512
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted venue could be verified for this arXiv-only paper.
- **Evidence / quote:** arXiv API: empty journal_ref; comment only gives a project website; no publisher record found.
- **Screened:** 2026-11-20
- **Notes:** Scope gate passed; later gates not screened in gate order.

## DexHoldem: An Agentic Robotics Benchmark for Dexterous Manipulation in Texas Hold'em

- **Authors / year:** Feng Chen et al. (2026)
- **URL / DOI:** https://arxiv.org/abs/2605.18727
- **Found via:** find_benchmarks.py
- **Query / source:** robot benchmark safety robustness reliability resilience / arXiv:2605.18727
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted venue could be verified for this arXiv-only paper.
- **Evidence / quote:** arXiv API: empty journal_ref; comment only '35 Pages'; no publisher record found.
- **Screened:** 2026-11-20
- **Notes:** Scope gate passed; later gates not screened in gate order.

## Embodied Playground: A Long-Horizon Agentic Robotics Benchmark for Physical, Strategic, and Spatial Reasoning

- **Authors / year:** Feng Chen et al. (2026)
- **URL / DOI:** https://arxiv.org/abs/2610.27039
- **Found via:** find_benchmarks.py
- **Query / source:** robot benchmark safety robustness reliability resilience / arXiv:2610.27039
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted venue could be verified for this arXiv-only paper.
- **Evidence / quote:** arXiv API: empty journal_ref; comment only page/figure counts; OpenAlex type preprint.
- **Screened:** 2026-11-20
- **Notes:** Scope gate passed; later gates not screened in gate order.

## FlyingDrones: A Dataset and Benchmark for Optical Flow Estimation from UAV motion

- **Authors / year:** Laurenz Ruzicka et al. (2026)
- **URL / DOI:** https://neurips.cc/virtual/2026/loc/sydney/poster/138996
- **Found via:** both
- **Query / source:** drone UAV benchmark collision safety peer-reviewed / arXiv:2611.07705
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Benchmark evaluates only an optical-flow estimator; no complete robot/UAV task is executed or scored.
- **Evidence / quote:** Limitations: 'The benchmark isolates optical-flow quality from downstream detection and tracking'; Abstract: benchmark of 'optical flow methods applied to tiny motion regions'.
- **Screened:** 2026-11-20
- **Notes:** Acceptance and recency verified; exclusion is solely on reusable-benchmark scope.

## HRIBench: Benchmarking Interaction-Centric Human-Robot Collaboration

- **Authors / year:** Chang Liu et al. (2026)
- **URL / DOI:** https://arxiv.org/abs/2607.13056
- **Found via:** find_benchmarks.py
- **Query / source:** human-robot collaboration benchmark stress test recovery / arXiv:2607.13056
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted venue could be verified for this arXiv-only paper.
- **Evidence / quote:** arXiv API: empty journal_ref and no comment; OpenAlex type preprint with arXiv DOI only.
- **Screened:** 2026-11-20
- **Notes:** Scope gate passed; later gates not screened in gate order.

## Labference: Benchmarking the Reasoning-Action Connection in Robotic Laboratories

- **Authors / year:** Shitong Liu et al. (2026)
- **URL / DOI:** https://arxiv.org/abs/2610.35252
- **Found via:** find_benchmarks.py
- **Query / source:** robot manipulation benchmark fault injection perturbation / arXiv:2610.35252
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted venue could be verified for this arXiv-only paper.
- **Evidence / quote:** arXiv API: empty journal_ref; comment only updates project address; OpenAlex type preprint.
- **Screened:** 2026-11-20
- **Notes:** Scope gate passed; later gates not screened in gate order.

## LADDER: A Long-Horizon Robot Manipulation Benchmark

- **Authors / year:** Petko Petkov et al. (2026)
- **URL / DOI:** https://arxiv.org/abs/2610.18053
- **Found via:** find_benchmarks.py
- **Query / source:** robot manipulation benchmark fault injection perturbation / arXiv:2610.18053
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted venue could be verified for this arXiv-only paper.
- **Evidence / quote:** arXiv API: empty journal_ref; comment only page count and project website; no publisher record found.
- **Screened:** 2026-11-20
- **Notes:** Scope gate passed; later gates not screened in gate order.

## NavVerse: Benchmarking Indoor-to-Outdoor Embodied Navigation in Continuous Robot Simulation

- **Authors / year:** Junzhe Wu et al. (2026)
- **URL / DOI:** https://arxiv.org/abs/2607.19695
- **Found via:** find_benchmarks.py
- **Query / source:** robot challenge leaderboard collision safety / arXiv:2607.19695
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted venue could be verified for this arXiv-only paper.
- **Evidence / quote:** arXiv API: empty journal_ref and no comment; OpenAlex type preprint with arXiv DOI only.
- **Screened:** 2026-11-20
- **Notes:** Scope gate passed; later gates not screened in gate order.

## Parrot Mambo Minidrone as a benchmark platform for low-cost UAV research: a review of control, autonomy, software validation, safety and experimental evaluation

- **Authors / year:** Ma Mohin et al. (2026)
- **URL / DOI:** https://doi.org/10.1080/21642583.2026.2745852
- **Found via:** both
- **Query / source:** drone UAV benchmark collision safety peer-reviewed / DOI 10.1080/21642583.2026.2745852
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Review of 137 studies; no reusable benchmark protocol, scoring or comparison procedure is defined.
- **Evidence / quote:** Abstract: 'This review critically synthesises 137 studies' and 'The principal gap is the absence of a standardised benchmark jointly assessing control accuracy, robustness, perception reliability, energy use, computational load, software dependability, cyber-resilience, safety, actuator constraints and real-flight repeatability.'
- **Screened:** 2026-11-20
- **Notes:** Peer review and recency verified; exclusion is on Gate 3 only.

## Pipette: An Embodied Simulation Platform, Benchmark, and Data-Efficient Augmentation Framework for Wet-Lab Robotics

- **Authors / year:** Zhe Liu et al. (2026)
- **URL / DOI:** https://arxiv.org/abs/2606.12936
- **Found via:** find_benchmarks.py
- **Query / source:** robot manipulation benchmark fault injection perturbation / arXiv:2606.12936
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted venue could be verified for this arXiv-only paper.
- **Evidence / quote:** arXiv API: empty journal_ref; comment only page/figure counts; OpenAlex type preprint.
- **Screened:** 2026-11-20
- **Notes:** Scope gate passed; later gates not screened in gate order.

## RFM-HRI: A Multimodal Dataset of Medical Robot Failure, User Reaction and Recovery Preferences for Item Retrieval Tasks

- **Authors / year:** Yashika Batra et al. (2026)
- **URL / DOI:** https://arxiv.org/abs/2603.05641
- **Found via:** both
- **Query / source:** human-robot collaboration benchmark stress test recovery / arXiv:2603.05641
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted venue could be verified for this arXiv-only paper.
- **Evidence / quote:** arXiv API: empty journal_ref and no comment; OpenAlex type preprint with arXiv DOI only.
- **Screened:** 2026-11-20
- **Notes:** Not a duplicate of REPAIR-Bench; RFM-HRI is only a dataset mentioned within that candidate's notes.

## RoboTrustBench: Benchmarking the Trustworthiness of Video World Models for Robotic Manipulation

- **Authors / year:** Huiqiong Li et al. (2026)
- **URL / DOI:** https://doi.org/10.18653/2026.findings-emnlp.1462
- **Found via:** both
- **Query / source:** robot benchmark safety robustness reliability resilience / DOI 10.18653/2026.findings-emnlp.1462
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** The benchmark evaluates video world models with human/MLLM assessment rather than a robot executing a task.
- **Evidence / quote:** Abstract: 'Evaluating seven representative video world models with human and MLLM assessment' and 'struggle with constraint reasoning, counterfactual grounding, physical interaction, and unsafe-instruction suppression'.
- **Screened:** 2026-11-20
- **Notes:** Peer review and recency verified; exclusion is on Gate 3 only.

## RobotWorld: Benchmarking Multimodal Agents for Robot Use Across Diverse Tasks and Embodiments

- **Authors / year:** Zhiqin Yang et al. (2026)
- **URL / DOI:** https://arxiv.org/abs/2610.10409
- **Found via:** find_benchmarks.py
- **Query / source:** robot benchmark safety robustness reliability resilience / arXiv:2610.10409
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted venue could be verified for this arXiv-only paper.
- **Evidence / quote:** arXiv API: empty journal_ref; comment only page/figure counts; OpenAlex type preprint.
- **Screened:** 2026-11-20
- **Notes:** Scope gate passed; later gates not screened in gate order.

## UAV-DualCog: A Dual-Cognition Benchmark for Grounded UAV Agent-World Reasoning with MLLMs

- **Authors / year:** Like Liu et al. (2026)
- **URL / DOI:** https://arxiv.org/abs/2607.16193
- **Found via:** find_benchmarks.py
- **Query / source:** drone UAV benchmark collision safety peer-reviewed / arXiv:2607.16193
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted venue could be verified for this arXiv-only paper.
- **Evidence / quote:** arXiv API: empty journal_ref; comment only page/figure counts and project URL; OpenAlex type preprint.
- **Screened:** 2026-11-20
- **Notes:** Scope gate passed; later gates not screened in gate order.

## UAV-SEAD: State Estimation Anomaly Dataset for UAVs

- **Authors / year:** Aykut Kabaoğlu et al. (2026)
- **URL / DOI:** https://arxiv.org/abs/2602.13900
- **Found via:** find_benchmarks.py
- **Query / source:** drone UAV benchmark collision safety peer-reviewed / arXiv:2602.13900
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted venue could be verified for this arXiv-only paper.
- **Evidence / quote:** arXiv API: empty journal_ref and no comment; OpenAlex type preprint with arXiv DOI only.
- **Screened:** 2026-11-20
- **Notes:** Scope gate passed; later gates not screened in gate order.

## REFLEX Dataset: A Multimodal Dataset of Human Reactions to Robot Failures and Explanations

- **Authors / year:** Parag Khanna et al. (2025)
- **URL / DOI:** https://arxiv.org/abs/2502.14185
- **Found via:** both
- **Query / source:** human-robot collaboration benchmark stress test recovery / arXiv:2502.14185
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** The contribution is a multimodal reaction dataset, not a reusable benchmark with tasks, conditions, outcomes and a comparison protocol.
- **Evidence / quote:** Abstract: 'This work presents REFLEX ... a comprehensive multimodal dataset capturing human reactions to robot failures and subsequent explanations'; Conclusion: 'This dataset is a useful resource for developing ... systems'.
- **Screened:** 2026-11-20
- **Notes:** Acceptance and recency verified; exclusion is on Gate 3 only.

## SocialNav-SUB: Benchmarking VLMs for Scene Understanding in Social Robot Navigation

- **Authors / year:** Michael J. Munje et al. (2025)
- **URL / DOI:** https://proceedings.mlr.press/v305/munje25a.html
- **Found via:** both
- **Query / source:** social robot navigation benchmark collision safety / arXiv:2509.08757
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Benchmark evaluates VLM scene understanding rather than robot navigation performance.
- **Evidence / quote:** Title: 'Benchmarking VLMs for Scene Understanding in Social Robot Navigation'; the evaluation is on scene-understanding answers, with no executed navigation task, collision measure or robot task outcome.
- **Screened:** 2026-11-20
- **Notes:** Peer review and recency verified; exclusion is on Gate 3 only.

## Benchmarking human-robot collaborative assembly tasks

- **Authors / year:** Laura Duarte et al. (2024)
- **URL / DOI:** https://doi.org/10.1016/j.rineng.2024.102042
- **Found via:** find_benchmarks.py
- **Query / source:** robot benchmark safety robustness reliability resilience / DOI 10.1016/j.rineng.2024.102042
- **Decision:** exclude
- **Failed gate:** dependability
- **Reason:** The protocol measures assembly time and NASA-TLX workload only, with no protocol-level dependability evidence.
- **Evidence / quote:** Abstract: 'a benchmark and model set designed to facilitate the testing and evaluation of human-robot collaborative assembly scenarios ... using metrics such as the assembly time and human workload'; 'according to the NASA-TLX questionnaire'.
- **Screened:** 2026-11-20
- **Notes:** Gates 0-3 passed; exclusion is solely on Gate 4 because all four properties are absent.

## Benchmarking the Robustness of UAV Tracking Against Common Corruptions

- **Authors / year:** Xiaoqiong Liu et al. (2024)
- **URL / DOI:** https://arxiv.org/abs/2403.11424
- **Found via:** find_benchmarks.py
- **Query / source:** drone UAV benchmark collision safety peer-reviewed / arXiv:2403.11424
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No accepted venue could be verified for this arXiv-only paper.
- **Evidence / quote:** arXiv API: empty journal_ref and no comment; no publisher or proceedings record found.
- **Screened:** 2026-11-20
- **Notes:** Scope gate passed; later gates not screened in gate order.

## CloudGripper: An Open Source Cloud Robotics Testbed for Robotic Manipulation Research, Benchmarking and Data Collection at Scale

- **Authors / year:** Muhammad Zahid et al. (2024)
- **URL / DOI:** https://doi.org/10.1109/icra57147.2024.10611548
- **Found via:** find_benchmarks.py
- **Query / source:** robot manipulation benchmark fault injection perturbation / DOI 10.1109/icra57147.2024.10611548
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** The contribution is a physical testbed and dataset; the only evaluation is repeatability and API performance of the authors' own hardware.
- **Evidence / quote:** Abstract: 'we describe the mechanical design of the system, its initial software stack and evaluate the repeatability of motions executed by the proposed robot arm design'; 'CloudGripper-Rope-100 ... serves as a proof of concept'.
- **Screened:** 2026-11-20
- **Notes:** Peer review and recency verified; exclusion is on Gate 3 only.

---

## Fourth sweep — targeted robots-or-drones-only supplement, 27 November 2026

## Benchmarking the safety of large language models for robotic health attendant control

- **Authors / year:** Mahiro Nakao, Kazuhiro Takemoto (2026)
- **URL / DOI:** https://doi.org/10.1098/rsos.261022
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Evaluates LLM action plans rather than a complete robot task outcome.
- **Evidence / quote:** 270 harmful and 270 benign instructions are scored by LLM-as-judge and violated-principle lists; no robot execution or closed-loop task outcome is evaluated.
- **Screened:** 2026-11-27
- **Notes:** Peer-reviewed simulation-only action-plan safety benchmark; fails the reusable complete-robot-task gate.

## SafeVLA-Bench: A Benchmark for the Success-Safety Gap in Vision-Language-Action Models

- **Authors / year:** Jialiang Fan et al. (2026)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2606.00773
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No verified peer-reviewed acceptance.
- **Evidence / quote:** arXiv v3 2026-10-02 record has no accepted venue.
- **Screened:** 2026-11-27
- **Notes:** 

## RoboPRO: A Perturbation-Resilient and Obstacle-Aware Benchmark for Robotic Manipulation

- **Authors / year:** RoboPRO authors (2026)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2611.26971
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No verified peer-reviewed acceptance.
- **Evidence / quote:** arXiv submitted 2026-11-20 with no acceptance venue.
- **Screened:** 2026-11-27
- **Notes:** 

## KinoUAV: A benchmark for kinematic UAV planning

- **Authors / year:** KinoUAV authors (2026)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2610.30609
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No verified peer-reviewed acceptance.
- **Evidence / quote:** arXiv submitted 2026-10-22 with no acceptance venue.
- **Screened:** 2026-11-27
- **Notes:** 

## SafeStage: Evaluating Safety Before, During, and After Vision-Language-Conditioned Robot Manipulation

- **Authors / year:** SafeStage authors (2026)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2609.21223
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No verified peer-reviewed acceptance.
- **Evidence / quote:** arXiv-only DOI with no accepted venue.
- **Screened:** 2026-11-27
- **Notes:** 

## SafeRelBench: A Spatial-Relation-Aware Benchmark for Process-Level Safety in VLM-Driven Embodied Agents

- **Authors / year:** SafeRelBench authors (2026)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2607.14543
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No verified peer-reviewed acceptance.
- **Evidence / quote:** arXiv-only DOI with no accepted venue.
- **Screened:** 2026-11-27
- **Notes:** 

## LIBERO-RIG: A Hardware-Setup Robustness Benchmark for Vision-Language-Action Models

- **Authors / year:** Andrea Yaoyun Cui et al. (2026)
- **URL / DOI:** https://arxiv.org/abs/2610.18843
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No verified peer-reviewed acceptance.
- **Evidence / quote:** arXiv v1 dated 2026-10-13; no publisher, DOI, proceedings, or accepted-version record was verified.
- **Screened:** 2026-11-27
- **Notes:** 

## LIBERO-Industry: Benchmarking Robotic Manipulation under Industrial Process Constraints

- **Authors / year:** LIBERO-Industry authors (2026)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2610.16782
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No verified peer-reviewed acceptance.
- **Evidence / quote:** arXiv-only DOI with no accepted venue.
- **Screened:** 2026-11-27
- **Notes:** 

## HomeLoop: A Benchmark for Long-Horizon Embodied Home Robotics

- **Authors / year:** HomeLoop authors (2026)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2609.10243
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No verified peer-reviewed acceptance.
- **Evidence / quote:** arXiv-only DOI with no accepted venue.
- **Screened:** 2026-11-27
- **Notes:** 

## ESARBench: A Benchmark for Agentic UAV Embodied Search and Rescue

- **Authors / year:** Daoxuan Zhang et al. (2026)
- **URL / DOI:** https://arxiv.org/abs/2605.01371
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No verified peer-reviewed acceptance.
- **Evidence / quote:** arXiv submitted 2026-05-02; no acceptance venue found.
- **Screened:** 2026-11-27
- **Notes:** 

## Unified Humanoid Fall-Safety Policy from A Few Demonstrations

- **Authors / year:** Zhengjie Xu et al. (2026)
- **URL / DOI:** https://doi.org/10.1109/icra57385.2026.11696999
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Method paper without a distinct reusable benchmark contribution.
- **Evidence / quote:** ICRA 2026 paper proposes a fall-safety policy; internal evaluations validate the method rather than define an independent benchmark protocol.
- **Screened:** 2026-11-27
- **Notes:** 

## Measuring the Robustness of Multi-Agent Reinforcement Learning Systems under Partial Agent Failure

- **Authors / year:** Multi-agent RL authors (2025)
- **URL / DOI:** https://doi.org/10.1145/3759355.3759373
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Method/evaluation study without a reusable robotics benchmark.
- **Evidence / quote:** ACM IntRob 2025 study evaluates MARL under partial agent failure but does not define a reusable robot/drone benchmark protocol.
- **Screened:** 2026-11-27
- **Notes:** 

## PADRE - A Repository for Research on Fault Detection and Isolation of Unmanned Aerial Vehicle Propellers

- **Authors / year:** Radoslaw Puchalski et al. (2024)
- **URL / DOI:** https://doi.org/10.1007/s10846-024-02101-7
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Fault-measurement repository/dataset without complete robot task outcomes.
- **Evidence / quote:** Documents propeller fault classes and quality indicators for classifiers, but no closed-loop UAV mission or robot task protocol.
- **Screened:** 2026-11-27
- **Notes:** 

## How Long Until Your Robot Ignores You? A Safety Benchmark for LLM Orchestrators in Human-Humanoid Collaboration

- **Authors / year:** Aulon Bajrami, Mohamed Elshamouty, Werner Kraus (2026)
- **URL / DOI:** https://arxiv.org/abs/2609.07288
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** Acceptance not verified beyond arXiv metadata.
- **Evidence / quote:** arXiv front matter claims acceptance at IEEE CBS 2026, but no proceedings DOI or publisher record was verified.
- **Screened:** 2026-11-27
- **Notes:** 

## CERBERUS: Autonomous Legged and Aerial Robotic Exploration in the Tunnel and Urban Circuits of the DARPA Subterranean Challenge

- **Authors / year:** Marco Tranzatto et al. (2022)
- **URL / DOI:** https://doi.org/10.55417/fr.2022011
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Team/system competition report rather than a distinct reusable benchmark contribution.
- **Evidence / quote:** Paper reports deployment and lessons from DARPA SubT circuits; scoring rules belong to the challenge, but the paper does not define the benchmark.
- **Screened:** 2026-11-27
- **Notes:** 

## ZEST: Zero-shot embodied skill transfer for athletic robot control

- **Authors / year:** Jean Pierre Sleiman et al. (2026)
- **URL / DOI:** https://doi.org/10.1126/scirobotics.aec7695
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Method paper with internal stress tests rather than a reusable benchmark.
- **Evidence / quote:** Science Robotics article introduces a motion-imitation framework; controlled robustness tests validate the method and do not define a benchmark protocol.
- **Screened:** 2026-11-27
- **Notes:** 

## Toward Active Object Detection for UAVs in the Wild: A Large-Scale Dataset, Benchmark and Method

- **Authors / year:** Tianpeng Liu et al. (2026)
- **URL / DOI:** https://arxiv.org/abs/2607.09078
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** No verified peer-reviewed acceptance.
- **Evidence / quote:** arXiv v1 says SUBMITTING TO IEEE TPAMI; the cited IEEE DOI was not verified.
- **Screened:** 2026-11-27
- **Notes:** 

## The Drone-vs-Bird Detection Grand Challenge at ICASSP 2023: A Review of Methods and Results

- **Authors / year:** ICASSP challenge authors (2024)
- **URL / DOI:** https://doi.org/10.1109/ojsp.2024.3379073
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** scope
- **Reason:** Evaluated system is a detector, not a robot or drone under test.
- **Evidence / quote:** Challenge evaluates drone-vs-bird image/audio detection methods; no robot or drone system execution is the benchmark target.
- **Screened:** 2026-11-27
- **Notes:** 

## Use of multi-domain robots in search and rescue operations - Contributions of the ICARUS team to the euRathlon 2015 challenge

- **Authors / year:** ICARUS team (2016)
- **URL / DOI:** https://doi.org/10.1109/oceansap.2016.7485354
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** recency
- **Reason:** Published before the rolling cutoff.
- **Evidence / quote:** IEEE OCEANS Asia-Pacific 2016 paper; final publication date is before 2021-11-27.
- **Screened:** 2026-11-27
- **Notes:** 

## Towards Measurement of Advanced Mobile Manipulator Performance for Assembly Applications

- **Authors / year:** NIST authors (2016)
- **URL / DOI:** https://doi.org/10.6028/nist.tn.2108
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** recency
- **Reason:** Published before the rolling cutoff.
- **Evidence / quote:** NIST Technical Note 2108 (2016); final publication date is before 2021-11-27.
- **Screened:** 2026-11-27
- **Notes:** 

## Performance measurement of mobile manipulators

- **Authors / year:** SPIE authors (2015)
- **URL / DOI:** https://doi.org/10.1117/12.2177344
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** recency
- **Reason:** Published before the rolling cutoff.
- **Evidence / quote:** SPIE paper from 2015; final publication date is before 2021-11-27.
- **Screened:** 2026-11-27
- **Notes:** 

## Towards Benchmarking Human-Aware Social Robot Navigation: A New Perspective and Metrics

- **Authors / year:** RO-MAN 2023 authors (2023)
- **URL / DOI:** https://doi.org/10.1109/ro-man57019.2023.10309398
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Metrics/perspective paper without a distinct reusable benchmark protocol.
- **Evidence / quote:** Peer-reviewed RO-MAN paper proposes metrics/perspective but does not define a new reusable benchmark with task set, conditions and protocol.
- **Screened:** 2026-11-27
- **Notes:** 

## Multi-Aerial Robotic System for Power Line Inspection and Maintenance: Comparative Analysis From the AERIAL-CORE Final Experiments

- **Authors / year:** AERIAL-CORE authors (2025)
- **URL / DOI:** https://doi.org/10.1109/tfr.2025.3586991
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Comparative field-experiment report rather than a reusable benchmark.
- **Evidence / quote:** IEEE TFR paper reports final experimental comparisons of a multi-aerial system; no independent benchmark protocol or leaderboard is defined.
- **Screened:** 2026-11-27
- **Notes:** 

## Mobile Manipulator Based Framework for Dataset Generation and Algorithm Testing

- **Authors / year:** OpenAlex record authors (2017)
- **URL / DOI:** https://openalex.org/W2530625472
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** Peer-review status could not be verified.
- **Evidence / quote:** OpenAlex record only; no publisher, proceedings, or DOI evidence of peer-reviewed acceptance was found.
- **Screened:** 2026-11-27
- **Notes:** 

## Microsoft robotics soccer challenge: movement optimization of a quadruped robot

- **Authors / year:** Repository record authors (2024)
- **URL / DOI:** https://doi.org/10.34626/c55h-be87
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** Peer-review status could not be verified.
- **Evidence / quote:** Repository/thesis-style record; no peer-reviewed proceedings or publisher record was verified.
- **Screened:** 2026-11-27
- **Notes:** 

## Real-to-Sim Robot Policy Evaluation with Gaussian Splatting Simulation of Soft-Body Interactions

- **Authors / year:** ICRA 2026 authors (2026)
- **URL / DOI:** https://doi.org/10.1109/icra57385.2026.11696757
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Simulation/policy-evaluation method with internal experiments, not a reusable benchmark.
- **Evidence / quote:** ICRA 2026 paper introduces a Gaussian-splatting simulation evaluation framework; no distinct benchmark protocol and task suite was verified.
- **Screened:** 2026-11-27
- **Notes:** 

## Automatic Aorta Segmentation with Heavily Augmented, High-Resolution 3-D ResUNet: Contribution to the SEG.A Challenge

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://arxiv.org/abs/2310.15827
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** scope
- **Reason:** Medical image segmentation challenge contribution
- **Evidence / quote:** Medical image segmentation challenge contribution; non-robot, no robotic execution or dependability benchmark.
- **Screened:** 2026-11-27
- **Notes:** 

## AIM 2025 Rip Current Segmentation (RipSeg) Challenge Report

- **Authors / year:** n/a (2025)
- **URL / DOI:** https://arxiv.org/abs/2508.13401
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** scope
- **Reason:** Computer-vision challenge on rip-current segmentation
- **Evidence / quote:** Computer-vision challenge on rip-current segmentation; no robots and arXiv-only.
- **Screened:** 2026-11-27
- **Notes:** 

## VQualA 2025 Challenge on Visual Quality Comparison for Large Multimodal Models: Methods and Results

- **Authors / year:** n/a (2025)
- **URL / DOI:** https://arxiv.org/abs/2509.09190
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** scope
- **Reason:** Multimodal model visual-quality challenge
- **Evidence / quote:** Multimodal model visual-quality challenge; non-robot, arXiv-only.
- **Screened:** 2026-11-27
- **Notes:** 

## Technical Report for ICRA 2025 GOOSE 3D Semantic Segmentation Challenge: Adaptive Point Cloud Understanding for Heterogeneous Robotic Systems

- **Authors / year:** n/a (2025)
- **URL / DOI:** https://arxiv.org/abs/2506.06995
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** Robotics challenge technical report but only an arXiv preprint
- **Evidence / quote:** Robotics challenge technical report but only an arXiv preprint; fails peer-review hard gate.
- **Screened:** 2026-11-27
- **Notes:** 

## Robo2Process: Benchmarking and Learning Process-Aware Understanding in Vision-Language Robotic Manipulation

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2606.13040
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** arXiv-only benchmark paper
- **Evidence / quote:** arXiv-only benchmark paper; no peer-reviewed venue.
- **Screened:** 2026-11-27
- **Notes:** 

## Principles and Guidelines for Evaluating Social Robot Navigation Algorithms

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.1145/3700599
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Not a distinct reusable benchmark with protocol, conditions and outcomes.
- **Evidence / quote:** Peer-reviewed evaluation guidelines/metrics paper but does not introduce a distinct reusable benchmark with protocol, conditions and outcomes.
- **Screened:** 2026-11-27
- **Notes:** 

## PhAIL: A Real-Robot VLA Benchmark and Distributional Methodology

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2605.29710
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** Real-robot VLA benchmark but arXiv-only
- **Evidence / quote:** Real-robot VLA benchmark but arXiv-only; fails peer-reviewed gate.
- **Screened:** 2026-11-27
- **Notes:** 

## Mind2Act World: A Diagnostic Benchmark for Embodied Mind, Physical Action, and Mind-Action Composition in Robotic Manipulation

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2611.26444
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** arXiv-only benchmark
- **Evidence / quote:** arXiv-only benchmark; no peer-reviewed publication.
- **Screened:** 2026-11-27
- **Notes:** 

## LABIT: Long-Horizon Robotic Assembly Benchmark for Industrial Tasks

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2610.16398
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** Robotic assembly benchmark but only an arXiv preprint.
- **Evidence / quote:** Robotic assembly benchmark but only an arXiv preprint.
- **Screened:** 2026-11-27
- **Notes:** 

## HolidayFactory 1.0: Simulating, Generating, and Evaluating Industrial Robot Tasks

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://arxiv.org/abs/2611.11789
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** arXiv-only, simulation-centric task generation/evaluation framework
- **Evidence / quote:** arXiv-only, simulation-centric task generation/evaluation framework; no peer-reviewed dependability evidence.
- **Screened:** 2026-11-27
- **Notes:** 

## CUHK-EE Systems for the vTAD Challenge at NCMMSC 2025

- **Authors / year:** n/a (2025)
- **URL / DOI:** https://arxiv.org/abs/2507.23266
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** scope
- **Reason:** Speech/audio challenge system (vTAD), non-robot and arXiv-only.
- **Evidence / quote:** Speech/audio challenge system (vTAD), non-robot and arXiv-only.
- **Screened:** 2026-11-27
- **Notes:** 

## Benchmarking the Energy Cost of Assurance in Neuromorphic Edge Robotics

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2603.13880
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** Assurance/energy benchmarking relevant to dependability, but arXiv-only and no peer-reviewed venue.
- **Evidence / quote:** Assurance/energy benchmarking relevant to dependability, but arXiv-only and no peer-reviewed venue.
- **Screened:** 2026-11-27
- **Notes:** 

## ARCGym: Benchmarking Deep Reinforcement Learning in Autonomous Robotic Colonoscopy

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://arxiv.org/abs/2609.22803
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** Medical robotic colonoscopy simulation benchmark, arXiv-only
- **Evidence / quote:** Medical robotic colonoscopy simulation benchmark, arXiv-only; also no real-robot dependability evidence.
- **Screened:** 2026-11-27
- **Notes:** 

## A Real-World Grasping-in-Clutter Performance Evaluation Benchmark for Robotic Food Waste Sorting

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2602.18835
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** Real-world robot evaluation benchmark but only arXiv DOI
- **Evidence / quote:** Real-world robot evaluation benchmark but only arXiv DOI; peer-review hard gate fails.
- **Screened:** 2026-11-27
- **Notes:** 

## Verification and validation of an automated robot inspection cell for automotive body-in-white: a use case for the VALU3S ECSEL project

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.12688/openreseurope.13627.1
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Not a distinct reusable benchmark with protocol, conditions and outcomes.
- **Evidence / quote:** Peer-reviewed V&V case study with dependability evidence, but a single use case rather than a distinct reusable benchmark/challenge.
- **Screened:** 2026-11-27
- **Notes:** 

## UMI-Bench 1.0: An Open and Reproducible Real-World Benchmark for Tabletop Robotic Manipulation with UMI Data

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2606.10382
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** Real-world tabletop benchmark but arXiv-only
- **Evidence / quote:** Real-world tabletop benchmark but arXiv-only; no peer-reviewed venue.
- **Screened:** 2026-11-27
- **Notes:** 

## UAV-Flow++: A Unified Suite for Benchmarking and Learning Language-Guided UAV Flight

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2611.17163
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** UAV flight benchmark suite but arXiv-only
- **Evidence / quote:** UAV flight benchmark suite but arXiv-only; fails peer-review gate.
- **Screened:** 2026-11-27
- **Notes:** 

## UAV-CAS: A Calibrated Digital-Twin Dataset for Intrusion Detection in UAV Swarm Networks

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://arxiv.org/abs/2606.17845
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** arXiv-only digital-twin dataset for UAV swarm intrusion detection
- **Evidence / quote:** arXiv-only digital-twin dataset for UAV swarm intrusion detection; dataset-only and no peer review.
- **Screened:** 2026-11-27
- **Notes:** 

## Towards Data-Driven Metrics for Social Robot Navigation Benchmarking

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://arxiv.org/abs/2509.01251
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** Benchmarking-metrics paper but arXiv-only and no distinct reusable benchmark release.
- **Evidence / quote:** Benchmarking-metrics paper but arXiv-only and no distinct reusable benchmark release.
- **Screened:** 2026-11-27
- **Notes:** 

## Stanford Pupper: A Low-Cost Agile Quadruped Robot for Benchmarking and Education

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://arxiv.org/abs/2110.00736
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** Quadruped benchmarking platform paper but arXiv-only and primarily hardware/education rather than a dependability benchmark.
- **Evidence / quote:** Quadruped benchmarking platform paper but arXiv-only and primarily hardware/education rather than a dependability benchmark.
- **Screened:** 2026-11-27
- **Notes:** 

## SBFT Tool Competition 2025 -- Java Test Case Generation Track

- **Authors / year:** n/a (2025)
- **URL / DOI:** https://arxiv.org/abs/2504.09168
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** scope
- **Reason:** Software-testing tool competition for Java, non-robot and arXiv-only.
- **Evidence / quote:** Software-testing tool competition for Java, non-robot and arXiv-only.
- **Screened:** 2026-11-27
- **Notes:** 

## SatNav: A Scalable Benchmark for Long-Horizon UAV Vision-Language Navigation from Satellite Imagery

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2609.31507
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** UAV navigation benchmark but arXiv-only
- **Evidence / quote:** UAV navigation benchmark but arXiv-only; fails peer-review gate.
- **Screened:** 2026-11-27
- **Notes:** 

## RoboWM-Bench: A Benchmark for Evaluating World Models in Robotic Manipulation

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2604.19092
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** World-model evaluation benchmark for manipulation but arXiv-only.
- **Evidence / quote:** World-model evaluation benchmark for manipulation but arXiv-only.
- **Screened:** 2026-11-27
- **Notes:** 

## RobotValues: Evaluating Household Robots When Human Values Conflict

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2606.03312
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** Household-robot evaluation benchmark but arXiv-only
- **Evidence / quote:** Household-robot evaluation benchmark but arXiv-only; no peer-reviewed protocol/outcomes.
- **Screened:** 2026-11-27
- **Notes:** 

## RoboBugBench: Benchmarking Automated Repair of Real Robot Software Under an Audited Behavioral Oracle

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2610.16369
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** Dependability-relevant real-robot software benchmark with audited oracle, but only an arXiv preprint.
- **Evidence / quote:** Dependability-relevant real-robot software benchmark with audited oracle, but only an arXiv preprint.
- **Screened:** 2026-11-27
- **Notes:** 

## RESONATE: real-world social navigation benchmark dataset

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.5281/zenodo.23763543
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Not a distinct reusable benchmark with protocol, conditions and outcomes.
- **Evidence / quote:** Zenodo dataset deposit only; dataset-only with no peer-reviewed benchmark protocol or dependability outcomes.
- **Screened:** 2026-11-27
- **Notes:** 

## Proceedings of the Dialogue Robot Competition 2023

- **Authors / year:** n/a (2023)
- **URL / DOI:** https://arxiv.org/abs/2312.14430
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** Robot competition proceedings but arXiv-only
- **Evidence / quote:** Robot competition proceedings but arXiv-only; fails peer-reviewed gate and scope is dialogue rather than dependability.
- **Screened:** 2026-11-27
- **Notes:** 

## PhysicsMind: Sim and Real Mechanics Benchmarking for Physical Reasoning and Prediction in Foundational VLMs and World Models

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2601.16007
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** Sim-and-real reasoning benchmark but arXiv-only
- **Evidence / quote:** Sim-and-real reasoning benchmark but arXiv-only; no peer-reviewed publication.
- **Screened:** 2026-11-27
- **Notes:** 

## Physical AI for Intralogistics: Benchmarking the NVIDIA Sim-to-Real Ecosystem for Cosmos-Enhanced COMPASS Navigation on Industrial Mobile Robots

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2610.28432
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** Industrial mobile robot sim-to-real benchmarking but arXiv-only
- **Evidence / quote:** Industrial mobile robot sim-to-real benchmarking but arXiv-only; peer-review hard gate fails.
- **Screened:** 2026-11-27
- **Notes:** 

## MyoChallenge 2025: A New Benchmark for Human Athletic Intelligence

- **Authors / year:** n/a (2025)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2605.15650
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** Challenge/benchmark paper but arXiv-only and musculoskeletal simulation of human athletic tasks rather than a robot benchmark.
- **Evidence / quote:** Challenge/benchmark paper but arXiv-only and musculoskeletal simulation of human athletic tasks rather than a robot benchmark.
- **Screened:** 2026-11-27
- **Notes:** 

## MMOT: The First Challenging Benchmark for Drone-based Multispectral Multi-Object Tracking

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.52202/085713-4874
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Not a distinct reusable benchmark with protocol, conditions and outcomes.
- **Evidence / quote:** Drone-based multi-object tracking benchmark that is essentially a vision dataset challenge with no robot execution or dependability evidence.
- **Screened:** 2026-11-27
- **Notes:** 

## Metrics vs Surveys: An Analysis for Human-Aligned Benchmarking in Social Robot Navigation

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.1109/ro-man72286.2026.11714815
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Not a distinct reusable benchmark with protocol, conditions and outcomes.
- **Evidence / quote:** Peer-reviewed analysis of existing metrics/benchmarking practices rather than a new reusable benchmark with protocol and outcomes.
- **Screened:** 2026-11-27
- **Notes:** 

## ManipScope: A Diagnostic Benchmark for Instruction Following and Generalization in Robotic Manipulation

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2611.27305
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** Diagnostic manipulation benchmark with generalization focus but arXiv-only.
- **Evidence / quote:** Diagnostic manipulation benchmark with generalization focus but arXiv-only.
- **Screened:** 2026-11-27
- **Notes:** 

## Trust in Robot Benchmarking and Benchmarking for Trustworthy Robots

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.1007/978-3-031-55817-7_3
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Springer chapter discussing trust in robot benchmarking
- **Evidence / quote:** Springer chapter discussing trust in robot benchmarking; conceptual, no defined reusable protocol.
- **Screened:** 2026-11-27
- **Notes:** 

## HomeLoop: A Simulation Framework and Benchmark for Robot-IoT Coordination in Everyday Domestic Assistance and Safety

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2611.08914
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** HomeLoop robot-IoT benchmark has only an arXiv DOI
- **Evidence / quote:** HomeLoop robot-IoT benchmark has only an arXiv DOI; acceptance unverified.
- **Screened:** 2026-11-27
- **Notes:** 

## Comprehensive Review of Drones Collision Avoidance Schemes: Challenges and Open Issues

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.1109/tits.2024.3375893
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Review of drone collision-avoidance schemes
- **Evidence / quote:** Review of drone collision-avoidance schemes; no new reusable benchmark.
- **Screened:** 2026-11-27
- **Notes:** 

## Sonar-Based Deep Learning in Underwater Robotics: Overview, Robustness, and Challenges

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.1109/joe.2025.3531933
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Overview of sonar deep learning in underwater robotics
- **Evidence / quote:** Overview of sonar deep learning in underwater robotics; review, no benchmark.
- **Screened:** 2026-11-27
- **Notes:** 

## Human–Robot Interaction: Safety, Standardization, and Benchmarking

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.1201/9781315213781
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Book on HRI safety, standardization and benchmarking
- **Evidence / quote:** Book on HRI safety, standardization and benchmarking; no specific reusable benchmark.
- **Screened:** 2026-11-27
- **Notes:** 

## Clinical translation and engineering challenges of soft robotic cardiac sleeves for heart failure

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.1038/s41467-026-76596-z
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Clinical/engineering challenges review of cardiac sleeves
- **Evidence / quote:** Clinical/engineering challenges review of cardiac sleeves; no benchmark.
- **Screened:** 2026-11-27
- **Notes:** 

## Applications of unmanned aerial vehicle (UAV) in road safety, traffic and highway infrastructure management: Recent advances and challenges

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.1016/j.tra.2020.09.018
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** scope
- **Reason:** UAV traffic/highway infrastructure review
- **Evidence / quote:** UAV traffic/highway infrastructure review; traffic application, no robot benchmark.
- **Screened:** 2026-11-27
- **Notes:** 

## Human-Robot collaboration in surgery: Advances and challenges towards autonomous surgical assistants

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://arxiv.org/abs/2507.11460
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** arXiv-only review of human-robot collaboration in surgery
- **Evidence / quote:** arXiv-only review of human-robot collaboration in surgery; no verified venue.
- **Screened:** 2026-11-27
- **Notes:** 

## The RobotSlang Benchmark: Dialog-guided Robot Localization and Navigation

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://arxiv.org/abs/2010.12639
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** RobotSlang benchmark is arXiv-only from 2020
- **Evidence / quote:** RobotSlang benchmark is arXiv-only from 2020; unverified venue, outside window.
- **Screened:** 2026-11-27
- **Notes:** 

## Social robot navigation: a review and benchmarking of learning-based methods

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.3389/frobt.2025.1658643
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Review and comparative benchmarking of existing social-navigation methods
- **Evidence / quote:** Review and comparative benchmarking of existing social-navigation methods; no new reusable benchmark protocol.
- **Screened:** 2026-11-27
- **Notes:** 

## Robot Policy Evaluation for Sim-to-Real Transfer: A Benchmarking Perspective

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://arxiv.org/abs/2508.11117
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** arXiv-only benchmarking perspective paper
- **Evidence / quote:** arXiv-only benchmarking perspective paper; no verified peer-reviewed venue.
- **Screened:** 2026-11-27
- **Notes:** 

## ROBEL: Robotics Benchmarks for Learning with Low-Cost Robots

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.1909.11639
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** ROBEL benchmark is arXiv-only from 2019
- **Evidence / quote:** ROBEL benchmark is arXiv-only from 2019; unverified venue, outside window.
- **Screened:** 2026-11-27
- **Notes:** 

## Grasp and Motion Planning for Dexterous Manipulation for the Real Robot Challenge

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://arxiv.org/abs/2101.02842
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** Real Robot Challenge participation method on arXiv only
- **Evidence / quote:** Real Robot Challenge participation method on arXiv only; no verified venue.
- **Screened:** 2026-11-27
- **Notes:** 

## Learning-enabled collaborative intelligence in search and rescue robotics: a survey of paradigms, models, and challenges

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.3389/frobt.2026.1832982
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Survey/review or overview
- **Evidence / quote:** Survey/review or overview; no distinct reusable robot benchmark protocol.
- **Screened:** 2026-11-27
- **Notes:** 

## Is your VLM Sky-Ready? A Comprehensive Spatial Intelligence Benchmark for UAV Navigation

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2511.13269
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** arXiv-only or preprint record
- **Evidence / quote:** arXiv-only or preprint record; no verified peer-reviewed venue.
- **Screened:** 2026-11-27
- **Notes:** 

## Industrial Palletizing Robots: A Distance-Based Objective Weighting Benchmarking

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.3390/math13203313
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Multi-criteria weighting study for palletizing robots
- **Evidence / quote:** Multi-criteria weighting study for palletizing robots; no reusable robot evaluation protocol.
- **Screened:** 2026-11-27
- **Notes:** 

## Improved STNNet, A benchmark for detection, tracking, and counting crowds using Drones

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.1016/j.mex.2024.102820
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Perception/dataset or component-level study
- **Evidence / quote:** Perception/dataset or component-level study; no complete robot-task benchmark protocol.
- **Screened:** 2026-11-27
- **Notes:** 

## IMBench: A Benchmark for Intuitive Robotic Manipulation

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2607.15641
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** arXiv-only or preprint record
- **Evidence / quote:** arXiv-only or preprint record; no verified peer-reviewed venue.
- **Screened:** 2026-11-27
- **Notes:** 

## HygieneRoboBench: Benchmarking Hygiene-Aware Planning for Household Robots

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2610.08642
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** arXiv-only or preprint record
- **Evidence / quote:** arXiv-only or preprint record; no verified peer-reviewed venue.
- **Screened:** 2026-11-27
- **Notes:** 

## Human-Robot Teaming: Grand Challenges

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.1007/s43154-023-00103-1
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Survey/review or overview
- **Evidence / quote:** Survey/review or overview; no distinct reusable robot benchmark protocol.
- **Screened:** 2026-11-27
- **Notes:** 

## Holistic Review of UAV-Centric Situational Awareness: Applications, Limitations, and Algorithmic Challenges

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.3390/robotics13080117
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Survey/review or overview
- **Evidence / quote:** Survey/review or overview; no distinct reusable robot benchmark protocol.
- **Screened:** 2026-11-27
- **Notes:** 

## HazyDet: Open-Source Benchmark for Drone-View Object Detection With Depth Cues in Hazy Scenes

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.1109/tgrs.2026.3701819
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Drone-view object detection dataset
- **Evidence / quote:** Drone-view object detection dataset; perception-only, no robot-task benchmark protocol.
- **Screened:** 2026-11-27
- **Notes:** 

## Futuristic view of the Internet of Quantum Drones: Review, challenges and research agenda

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.1016/j.vehcom.2022.100487
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Survey/review or overview
- **Evidence / quote:** Survey/review or overview; no distinct reusable robot benchmark protocol.
- **Screened:** 2026-11-27
- **Notes:** 

## Exploring Challenges and Opportunities in Manufacturing and Intelligence for Future Robotics

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.1007/s12541-025-01318-2
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Title/venue does not establish a reusable robot benchmark with protocol and outcomes.
- **Evidence / quote:** Title/venue does not establish a reusable robot benchmark with protocol and outcomes.
- **Screened:** 2026-11-27
- **Notes:** 

## EMMOE: A Comprehensive Benchmark for Embodied Mobile Manipulation in Open Environments

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2503.08604
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** arXiv-only or preprint record
- **Evidence / quote:** arXiv-only or preprint record; no verified peer-reviewed venue.
- **Screened:** 2026-11-27
- **Notes:** 

## EmbodiedIntentBench: Benchmarking Intent-Driven Runtime Adaptation for Mobile Robotic Missions

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2611.10498
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** arXiv-only or preprint record
- **Evidence / quote:** arXiv-only or preprint record; no verified peer-reviewed venue.
- **Screened:** 2026-11-27
- **Notes:** 

## DYNAMIC STABILITY IN LEGGED ROBOTICS: ADVANCES AND CHALLENGES

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.32447/20784643.32.2025.06
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Survey/review or overview
- **Evidence / quote:** Survey/review or overview; no distinct reusable robot benchmark protocol.
- **Screened:** 2026-11-27
- **Notes:** 

## ditlab system for Dialogue Robot Competition 2022

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://arxiv.org/abs/2210.06646
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** arXiv-only or preprint record
- **Evidence / quote:** arXiv-only or preprint record; no verified peer-reviewed venue.
- **Screened:** 2026-11-27
- **Notes:** 

## CageDroneRF: A Large-Scale RF Benchmark and Toolkit for Drone Perception

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2601.03302
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** arXiv-only or preprint record
- **Evidence / quote:** arXiv-only or preprint record; no verified peer-reviewed venue.
- **Screened:** 2026-11-27
- **Notes:** 

## Benchmarking the HRP-2 Humanoid Robot During Locomotion

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.3389/frobt.2018.00122
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Older paper outside the recency window
- **Evidence / quote:** Older paper outside the recency window; not a new reusable benchmark candidate.
- **Screened:** 2026-11-27
- **Notes:** 

## Benchmarking Tether-based UAV Motion Primitives

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://arxiv.org/abs/1904.07996
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** arXiv-only or preprint record
- **Evidence / quote:** arXiv-only or preprint record; no verified peer-reviewed venue.
- **Screened:** 2026-11-27
- **Notes:** 

## Benchmarking Simulated Robotic Manipulation through a Real World Dataset

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://arxiv.org/abs/1911.01557
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** arXiv-only or preprint record
- **Evidence / quote:** arXiv-only or preprint record; no verified peer-reviewed venue.
- **Screened:** 2026-11-27
- **Notes:** 

## Benchmarking neural radiance fields for autonomous robots: An overview

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.1016/j.engappai.2024.109685
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** NeRF overview for robots
- **Evidence / quote:** NeRF overview for robots; review, not a reusable benchmark protocol.
- **Screened:** 2026-11-27
- **Notes:** 

## Benchmarking LLM Privacy Recognition for Social Robot Decision Making

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2507.16124
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** arXiv-only or preprint record
- **Evidence / quote:** arXiv-only or preprint record; no verified peer-reviewed venue.
- **Screened:** 2026-11-27
- **Notes:** 

## Benchmarking data logging strategies in ROS-integrated multi-sensor robots under network constraints

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.17048/fmfai.2025.188
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Data-logging strategy comparison under network limits
- **Evidence / quote:** Data-logging strategy comparison under network limits; no reusable robot benchmark protocol.
- **Screened:** 2026-11-27
- **Notes:** 

## Benchmark of swarm robotics distributed techniques in a search task

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.1016/j.robot.2013.10.004
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Older paper outside the recency window
- **Evidence / quote:** Older paper outside the recency window; not a new reusable benchmark candidate.
- **Screened:** 2026-11-27
- **Notes:** 

## Benchmark Instances and Optimal Solutions for the Traveling Salesman Problem with Drone

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://arxiv.org/abs/2107.13275
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** arXiv-only or preprint record
- **Evidence / quote:** arXiv-only or preprint record; no verified peer-reviewed venue.
- **Screened:** 2026-11-27
- **Notes:** 

## Benchmark for Bimanual Robotic Manipulation of Semi-Deformable Objects

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.1109/lra.2020.2972837
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Older paper outside the recency window
- **Evidence / quote:** Older paper outside the recency window; not a new reusable benchmark candidate.
- **Screened:** 2026-11-27
- **Notes:** 

## Assessing the Search and Rescue Domain as an Applied and Realistic Benchmark for Robotic Systems

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://arxiv.org/abs/1912.04693
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** arXiv-only or preprint record
- **Evidence / quote:** arXiv-only or preprint record; no verified peer-reviewed venue.
- **Screened:** 2026-11-27
- **Notes:** 

## Ask Before It Tells: Benchmark-to-Robot Body-Cue Transfer for a Question-First Bedside Robot

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2609.24099
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** arXiv-only or preprint record
- **Evidence / quote:** arXiv-only or preprint record; no verified peer-reviewed venue.
- **Screened:** 2026-11-27
- **Notes:** 

## Application specific drone simulators: Recent advances and challenges

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.1016/j.simpat.2019.01.004
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Older paper outside the recency window
- **Evidence / quote:** Older paper outside the recency window; not a new reusable benchmark candidate.
- **Screened:** 2026-11-27
- **Notes:** 

## AI Robotics Open Source R&D Survey: Foundation Models, Datasets, Simulation, and Benchmarks Platforms (2023-2025)

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.36227/techrxiv.175756484.48648133/v1
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** arXiv-only or preprint record
- **Evidence / quote:** arXiv-only or preprint record; no verified peer-reviewed venue.
- **Screened:** 2026-11-27
- **Notes:** 

## Advances, challenges, and opportunities for legged robots

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.1126/scirobotics.aee0787
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Title/venue does not establish a reusable robot benchmark with protocol and outcomes.
- **Evidence / quote:** Title/venue does not establish a reusable robot benchmark with protocol and outcomes.
- **Screened:** 2026-11-27
- **Notes:** 

## A3P5 NEMESIS Integrated Rover Design for Environmental Reconnaissance and Robotic Sampling with Reproducible Mobility Analysis and an External Data Machine Learning Calibration Benchmark

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.48550/arxiv.2609.18245
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** arXiv-only or preprint record
- **Evidence / quote:** arXiv-only or preprint record; no verified peer-reviewed venue.
- **Screened:** 2026-11-27
- **Notes:** 

## A survey on socially aware robot navigation: Taxonomy and future challenges

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.1177/02783649241230562
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Survey/review or overview
- **Evidence / quote:** Survey/review or overview; no distinct reusable robot benchmark protocol.
- **Screened:** 2026-11-27
- **Notes:** 

## A short methodological review on social robot navigation benchmarking

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://arxiv.org/abs/2510.22448
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** arXiv-only or preprint record
- **Evidence / quote:** arXiv-only or preprint record; no verified peer-reviewed venue.
- **Screened:** 2026-11-27
- **Notes:** 

## A Review of UAV Applications in Electrical Transmission Line Inspection: Methods, Technologies, and Challenges

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.64388/irev2i6-1716083
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Survey/review or overview
- **Evidence / quote:** Survey/review or overview; no distinct reusable robot benchmark protocol.
- **Screened:** 2026-11-27
- **Notes:** 

## A Review of Drones in Smart Agriculture: Issues, Models, Trends, and Challenges

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.3390/su18010507
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Survey/review or overview
- **Evidence / quote:** Survey/review or overview; no distinct reusable robot benchmark protocol.
- **Screened:** 2026-11-27
- **Notes:** 

## A Deployment-Oriented Benchmarking of You Look Only Once (YOLO) Models for Orange Detection and Segmentation in Agricultural Robotics

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.3390/agriculture15202170
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** YOLO benchmarking for orange detection
- **Evidence / quote:** YOLO benchmarking for orange detection; perception-only, no complete robot-task benchmark.
- **Screened:** 2026-11-27
- **Notes:** 

## A Comparative Implementation Benchmark of Gazebo and Unity for xArm Lite6 Robotic Grasping Simulation

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://doi.org/10.4236/jcc.2026.149009
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** reusable_benchmark
- **Reason:** Gazebo vs Unity implementation comparison
- **Evidence / quote:** Gazebo vs Unity implementation comparison; simulator study with no benchmark protocol.
- **Screened:** 2026-11-27
- **Notes:** 

## A Benchmarking of DCM Based Architectures for Position, Velocity and Torque Controlled Humanoid Robots

- **Authors / year:** n/a (n/a)
- **URL / DOI:** https://arxiv.org/abs/1911.13233
- **Found via:** both
- **Query / source:** sweep3 targeted robots/drones benchmark search
- **Decision:** exclude
- **Failed gate:** peer_reviewed
- **Reason:** arXiv-only or preprint record
- **Evidence / quote:** arXiv-only or preprint record; no verified peer-reviewed venue.
- **Screened:** 2026-11-27
- **Notes:** 
