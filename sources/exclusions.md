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
