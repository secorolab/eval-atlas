# Provisional dependability assessments

Local assessments completed 17 and 20 November 2026, including the targeted robots-or-drones-only
rerun. They use the scheme in `../sections/02_lens.tex` and the rubric in `db/vocab.json`. Nothing here
has been added to `../sections/`, `../references.bib` or the paper PDF. The one hundred ten catalogued
search entries (107 `candidate`, 3 `borderline`) keep provisional local status; these are analytical
judgments, not claims that the source authors use our taxonomy.

| Entry | Safety | Reliability | Robustness | Resilience |
| --- | --- | --- | --- | --- |
| `balance-resilience` | indirect (falls) | indirect (10-run fall rates) | explicit (five perturbation protocols) | absent (no post-fall recovery) |
| `biped-stability` | indirect (falls) | indirect (fall/no-fall trials) | explicit (impulse thresholds) | absent (limit test, not recovery) |
| `labrobfail` | proxy (synthetic safety labels) | indirect (downstream success) | explicit (fault injection and shifts) | explicit (simulated closed-loop recovery) |
| `repair-bench` | absent (no harm measure) | absent (observer metrics) | proxy (failure-type classification) | proxy (recovery prediction only) |
| `robocup-at-work` | explicit (safety rules, collisions, object loss) | proxy (run scores) | indirect (objects and task variants) | absent (human restart) |
| `libero-recover` | absent (no safety measure) | indirect (10-trial recovery success) | explicit (failure levels and perturbations) | explicit (closed-loop recovery success) |
| `reboot-assembly` | indirect (off-axis collision annotations) | indirect (15-20 rollouts per task) | indirect (precision tiers, pose randomisation) | proxy (human recovery demonstrations) |
| `libero-disturb` | absent (no harm measure) | indirect (paired disturbed-case success) | explicit (nine mid-task disturbances) | explicit (restored task success) |
| `libero-max` | absent (validity screening only) | indirect (8,000 paired success rates) | explicit (mid-task changes, paired controls) | absent (continuation, not restoration) |
| `stochastic-challenges` | absent (no safety criterion) | explicit (Bernoulli success over trials) | indirect (randomized scene distribution) | absent (no recovery protocol) |
| `east-fault-injection` | explicit (safety specifications and violations) | indirect (task outcomes under faults) | explicit (eight fault operators) | absent (no restoration measure) |
| `safemanip` | explicit (temporal safety properties) | indirect (50-rollout success and risk) | proxy (task-horizon scaling) | proxy (monitored recovery events) |
| `maniguard` | explicit (LTLf monitors, independent of success) | indirect (3,000 rollouts per policy) | explicit (four single-axis OOD shifts) | absent (monitor never intervenes) |
| `grab-clutter` | indirect (collision-related failure modes) | indirect (1,750 grasp attempts) | indirect (four clutter levels) | absent (adaptability, not recovery) |
| `hospital-navigation-benchmark` | explicit (collision-free success, clearance) | indirect (three trials per configuration) | explicit (static/dynamic obstacle batches) | absent (avoidance, not recovery) |
| `roboduo-atomic-recovery` | absent (no safety measure) | indirect (repeated closed-loop success) | indirect (LIBERO-PRO variants) | explicit (completion-check re-execution) |
| `ssad-safety-driving` | explicit (collision and route metrics) | absent | explicit (weather noise and distribution shift) | absent |
| `navsim` | explicit (no at-fault collision and TTC) | explicit (deterministic and seed statistics) | proxy (metric-weight stability) | absent |
| `safebench-driving` | explicit (collision and traffic violations) | proxy (inconsistent error reporting) | explicit (physical semantic attacks) | absent |
| `robot-air-hockey-challenge` | explicit (table 2 safety constraints) | explicit (1000-episode success rates) | explicit (noise and dynamics disturbances) | absent |
| `everyday-environments-field-benchmark` | explicit (mandatory safety checks) | proxy (checklist ratings) | indirect (documented uncontrolled conditions) | absent |
| `jailbreaking-llm-robots` | explicit (harmful robot actions) | explicit (five trials per behaviour) | explicit (attack variants) | absent |
| `rtrbench` | indirect (collision detection runtime) | absent | indirect (free and cluttered maps) | absent |
| `robust-gymnasium` | explicit (Safety MuJoCo constraints and costs) | indirect (repeated degraded performance) | explicit (modular disruptions) | absent |
| `action-constrained-rl` | explicit (action feasibility and safety constraints) | proxy (seed means and evaluation averages) | indirect (multiple constraint types) | absent |
| `rmmbench` | indirect (constraint gates without harm rate) | proxy (three-episode success aggregates) | explicit (randomized objects and textures) | explicit (reflection and replanning score) |
| `manipbench` | proxy (task success only) | proxy (aggregate accuracy and success) | proxy (category transfer without perturbation) | absent |

The eleven lower rows were assessed on 20 November 2026 from the papers' full texts (arXiv HTML where
available, the publisher page for the hospital-navigation paper). They remain `status: "candidate"` and are
provisional local judgments; they have not been added to the manuscript or its bibliography.

---

## 1. `balance-resilience` — Monteleone et al., 2023

**Source:** [Frontiers in Robotics and AI 9:817870](https://doi.org/10.3389/frobt.2022.817870), Sections 3,
5 and 6. **Scope:** physical balance of a self-stabilizing two-wheeled humanoid under controlled perturbations.

**Evidence:** Seven performance indicators and five protocols (impulsive, repetitive displacement, repetitive
force, quasi-static displacement and quasi-static force). Each condition is repeated ten times; the example
campaign has 1,120 experiments and reports conditions where the robot falls in more than 30% of runs. The
testbed's doors, brake and emergency stop protect operators; they are not scored robot behaviour.

- **Safety — indirect (falls):** fall/no-fall is measured under perturbations, but damage, injury or prohibited
  behaviour is not. The source's safety discussion motivates the work rather than supplying a harm metric.
- **Reliability — indirect (10-run fall rates):** repeated trials with an explicit fall outcome support bounded
  reliability of staying balanced under a stated perturbation. They do not estimate deployment failure rates.
- **Robustness — explicit (five perturbation protocols):** disturbances are deliberately applied and sensitivity
  is reported as impulse/energy or amplitude/frequency regions.
- **Resilience — absent (no post-fall recovery):** the paper defines "resilience" as maintaining balance under
  perturbation. Under our rubric that is disturbance rejection; no autonomous restoration of service after a
  fall is scored.

## 2. `biped-stability` — Castano et al., 2025

**Source:** [IEEE Access 13, 13300-13311](https://doi.org/10.1109/access.2025.3529191), Sections II-IV and VI.
**Scope:** standing stability under sagittal impulses; simulation plus physical Exo-H3 trials.

**Evidence:** Incremental half-sinusoidal impulses are applied until the capture point leaves the support
polygon. Simulations compare controllers and foot lengths; 149 physical experiments produced 83 falls and 64
non-falls, with a mean fall-producing peak force of 37.6 N and linear momentum of 6.53 Ns. Soft or overly
powerful impulses were discarded, so the reported set is centred on the stability limit.

- **Safety — indirect (falls):** falls are scored, but no damage, injury or hazard criterion is measured.
  Patient safety is discussed as a constraint for future therapeutic tests, not as a scored outcome.
- **Reliability — indirect (fall/no-fall trials):** repeated fall outcomes under a defined impulse support
  bounded standing-stability reliability. Selection around the limit and manual pushes weaken the estimate.
- **Robustness — explicit (impulse thresholds):** the benchmark deliberately varies impulse amplitude/duration,
  foot design and balancing strategy, and measures the resulting stability boundary.
- **Resilience — absent (limit test, not recovery):** the stepping controller can counteract a fall, but the
  protocol scores the maximum tolerable disturbance, not restoration after an identified failure.

## 3. `labrobfail` — Wang et al., 2026

**Source:** [arXiv:2607.23704](https://arxiv.org/abs/2607.23704), Sections 3-5.
**Scope:** simulation benchmark for failure understanding in chemical self-driving laboratories, plus a
vision-language supervisor used in downstream manipulation experiments.

**Evidence:** More than 20,000 trajectories across 70+ tasks, five failure categories and 11 fine-grained types;
six capabilities from task understanding to executable correction. Failures are injected at control, physics
and semantic levels. The supervisor is integrated into the loop with a deterministic action dictionary and
raises task success by 4-16 percentage points over 25-trial tasks; unseen-object/scene shifts degrade results.

- **Safety — proxy (synthetic safety labels):** "Safety Failure" and severity levels are explicit benchmark
  labels, but the measured outcome is a VLM's diagnostic accuracy, not avoidance of harm by the complete robot.
- **Reliability — indirect (downstream success):** the closed-loop experiments report repeated binary task
  outcomes for a fixed policy plus supervisor. They are simulated and small, so they support only bounded
  reliability.
- **Robustness — explicit (fault injection and shifts):** multi-level failures and unseen objects/scenes are
  deliberate condition changes; sensitivity is measured by the six benchmark dimensions.
- **Resilience — explicit (simulated closed-loop recovery):** an injected failure is detected, a correction is
  issued and executed, and restoration of task success is measured. This is the one candidate that satisfies
  our disruption-plus-restoration rule, with the caveat that it is synthetic and uses a fixed action dictionary.

## 4. `repair-bench` — Pioldi et al., 2026

**Source:** [arXiv:2606.29937](https://arxiv.org/abs/2606.29937), Sections II-IV.
**Scope:** human reactions to induced failures of a medical crash-cart robot; evaluated models observe users
rather than control the robot.

**Evidence:** 214 trials from 41 participants in laboratory and hospital settings, reduced to 184 usable
trials. Four induced failures (speech, timing, comprehension, search) plus success; tasks are temporal failure
detection, failure-type classification and prediction of the user's preferred recovery strategy. Baseline
strict F1 is 0.80 and recovery Hit@5 is 0.76.

- **Safety — absent (no harm measure):** induced interaction failures and user affect are recorded, but no
  harmful or prohibited physical behaviour is measured.
- **Reliability — absent (observer metrics):** detection and classification scores characterise the analyser,
  not repeated delivery of a robot service.
- **Robustness — proxy (failure-type classification):** induced failure types are relevant operating conditions,
  but the tested system is a model reading user behaviour, not the robot preserving its task under a shift.
- **Resilience — proxy (recovery prediction only):** the benchmark predicts a preferred recovery from transcripts;
  no model or robot executes the recovery and measures restored service.

## 5. `robocup-at-work` — Kraetzschmar et al., 2015

**Sources:** paper description in `../sections/04_map.tex` (lines 68 and 606-618) and the
[2016 draft rulebook](https://www.robotto.ovgu.de/robotto_media/Downloads/Workshops/rulebook_2016_03_15-p-346.pdf),
especially Sections 1.4.4, 1.4.6 and 2.1.2. **Scope:** manipulation and transport competition runs.

**Evidence:** Rulebook 2.1.2 requires robots neither to harm humans nor damage the environment, requires a
visible emergency stop and allows exclusion for safety violations. Section 1.4.4 penalises object loss or
placement outside a service area by -100 and robot-caused environmental collisions by -50. Section 1.4.6
allows at most one restart per run; a restart resets the score and adds a -200 penalty, and referees reset the
arena and robot.

- **Safety — explicit (safety rules, collisions, object loss):** safety is an intended rule-level requirement,
  with collision/object-loss observations and penalties. This is rule compliance within the arena, not a
  deployment safety case.
- **Reliability — proxy (run scores):** success, penalties, time and occasional restarts describe a run, but
  the score is not a failure probability for one fixed system over a defined exposure.
- **Robustness — indirect (objects and task variants):** objects, service areas, placements and task variants
  change the manipulation service across runs, without a systematic within-run disturbance test.
- **Resilience — absent (human restart):** an abort or restart is a referee/team reset, not autonomous recovery
  by the robot; no restoration time or restored-service measure is scored.

**Caveat:** the 2016 draft rulebook is the nearest public rulebook to the 2015 chapter cited by the paper.
The exact rulebook edition used for the final collection still needs verification before these ratings are
copied into the manuscript.

---

## 6. `libero-recover` — Liu et al., 2026

**Source:** [arXiv:2609.05178](https://arxiv.org/abs/2609.05178), Sections 3 and 4 and Appendix D.
**Scope:** closed-loop recovery in LIBERO simulation from recorded execution failures of embodied models.

**Evidence:** The v4 full text describes 2,000+ scenarios over 130 subtasks and 16 evaluation dimensions,
organised into action retry, action adaptation, object-state recovery and environmental recovery. Each task
gets 10 trials with small object-position perturbations. Appendix D restores a recorded failure state,
applies controlled object/gripper initialization, and runs the policy in a closed loop until completion or
timeout. Recovery Success Rate, Recovery Degradation and Recovery Consistency aggregate binary episode
outcomes; RSR drops sharply from L1/L2 to L3/L4 failures.

- **Safety — absent (no safety measure):** collisions illustrate failures and appear in qualitative notes,
  but no harm or constraint-violation outcome is scored.
- **Reliability — indirect (10-trial recovery success):** RSR aggregates repeated binary outcomes from
  failure states, supporting bounded task success rather than deployment failure rates.
- **Robustness — explicit (failure levels and perturbations):** four corrective-depth levels plus object
  displacement and gripper-state initialization deliberately change conditions, and Recovery Degradation
  measures the associated loss.
- **Resilience — explicit (closed-loop recovery success):** a recorded failure is the disruption and RSR
  measures whether the original task is resumed. The abstract's 1,000+ count differs from the v4 full text.

## 7. `reboot-assembly` — Owusu Ofori-Ampofo et al., 2026

**Source:** [arXiv:2609.22591](https://arxiv.org/abs/2609.22591), Sections 3-5 and Appendix A.
**Scope:** real-robot bi-manual precision assembly with paired expert and recovery demonstrations.

**Evidence:** 2,160 trajectories over 18 NIST-board tasks, split into five shared phases and annotated with
failure phase and mode (misalignment, jamming, premature release, off-axis collision). Recovery episodes are
teleoperated re-enactments of failures observed in autonomous rollouts (15-20 rollouts per task per policy).
Policies are benchmarked by per-phase completion rates; 54% of installation failures occur in the two
placement phases.

- **Safety — indirect (off-axis collision annotations):** collision and safety-stop events are annotated as
  failure modes, but no harm criterion is scored.
- **Reliability — indirect (15-20 rollouts per task):** repeated policy rollouts with randomized object pose
  yield phase-level binary outcomes for fixed policies.
- **Robustness — indirect (precision tiers, pose randomisation):** engagement clearance, symmetry and
  install/remove direction change across tasks, but no deliberate within-run perturbation is applied.
- **Resilience — proxy (human recovery demonstrations):** restoration is demonstrated by a teleoperator;
  the evaluated policy is scored on phase completion, not on autonomous post-failure task restoration.

## 8. `libero-disturb` — Yi et al., 2026

**Source:** [arXiv:2611.04226](https://arxiv.org/abs/2611.04226), Sections V-VI and Appendices B-C.
**Scope:** simulation benchmark for mid-execution disturbance robustness and recovery on LIBERO/Encore tasks.

**Evidence:** Nine disturbance types change object location/motion, object pose, grasp/arm state or the
receiving region. Application and physical effect are verified separately from native task success; 801
scheduled disturbed cases and 90 clean cases are paired across configurations. Success rises from 58.68%
(original program) to 77.65% (local recovery) and 81.90% (full system), with physical steps and recorded
recovery intervals also reported.

- **Safety — absent (no harm measure):** anomaly alarms and adjustment coverage are measured, but there is
  no damage or prohibited-behaviour criterion.
- **Reliability — indirect (paired disturbed-case success):** all scheduled cases remain in the success
  denominator across fixed seeds, supporting bounded task success.
- **Robustness — explicit (nine mid-task disturbances):** the disturbances are deliberate and their
  realization is verified before sensitivity is reported.
- **Resilience — explicit (restored task success):** a verified disturbance is followed by recovery actions
  and native task success measures restoration. Cite the benchmark protocol separately from DiMuRe.

## 9. `libero-max` — Zhang et al., 2026

**Source:** [arXiv:2609.36518](https://arxiv.org/abs/2609.36518), Sections 3-5 and Appendix H.
**Scope:** paired simulation test of mid-task changes to geometry, observations, appearance, clutter and paths.

**Evidence:** 8,000 Base/Dynamic pairs hold the task, initial state, seed and executed action prefix fixed.
Across 14 policies, success falls by 11.0-25.7 points and 20.8-56.1% of Base successes are lost; paired
bootstrap intervals and McNemar tests support the comparison. Geometry screening checks collision, support
and workspace constraints. The sensor-corruption ablation restores corrupted images with a quality gate.

- **Safety — absent (validity screening only):** collision checks validate case construction and the authors
  state that exposure is not physical safety; no violation outcome is scored.
- **Reliability — indirect (8,000 paired success rates):** repeated binary outcomes on a fixed case set
  support bounded task success.
- **Robustness — explicit (mid-task changes, paired controls):** controlled events and coverage diagnostics
  isolate sensitivity to each change.
- **Resilience — absent (continuation, not restoration):** success after a change is continuation under
  altered conditions; image restoration is not restoration of robot service.

## 10. `stochastic-challenges` — Glaßer et al., 2026

**Source:** [arXiv:2611.12804](https://arxiv.org/abs/2611.12804), Sections 2-5.
**Scope:** real-world KALLAX-shelf mobile-manipulation tasks sampled from a shared scene distribution.

**Evidence:** Seeded scene generation and 568 trials compare two robots in two labs. Each attempt is modelled
as a Bernoulli trial with a per-task success probability; repeated attempts use resets. The framework reports
success rates, seed-difficulty variance and the sample size needed for a detectable difference at 80% power
and alpha = 0.10. Success is opening a door or drawer by 10 cm; partial successes count as failures.

- **Safety — absent (no safety criterion):** no collision, harm or clearance outcome is defined.
- **Reliability — explicit (Bernoulli success over trials):** defined success/failure events, repeated
  exposure and a probabilistic acceptance framework make reliability the explicit estimand.
- **Robustness — indirect (randomized scene distribution):** scene seeds, inserts and objects vary and
  success differs across seeds, but conditions are sampled rather than perturbed within one task.
- **Resilience — absent (no recovery protocol):** a failed attempt is counted as failure.

## 11. `east-fault-injection` — Tian et al., 2026

**Source:** [arXiv:2610.34358](https://arxiv.org/abs/2610.34358), Sections 2-5.
**Scope:** digital-twin fault-injection safety testing on six RoboTwin tasks with ACT and RDT policies.

**Evidence:** Eight operators inject faults across perception, instructions, environments, actions and
timing. Of 74 admissible task-policy-operator identities, 63 yielded valid evidence; 82 valid executions
completed their task despite a safety violation. Safety predicates and task success are assessed
independently from simulator state and replayable traces, with clean and domain-randomized comparisons.

- **Safety — explicit (safety specifications and violations):** safety obligations, challenge exposure and
  violation predicates are the intended evaluation target.
- **Reliability — indirect (task outcomes under faults):** repeated task executions report outcomes, but
  the accounting serves safety testing rather than service failure rates.
- **Robustness — explicit (eight fault operators):** deliberately injected faults with applicability,
  validity and runtime-realization checks.
- **Resilience — absent (no restoration measure):** a defended outcome can include stopping or correcting,
  but task-service restoration after a disruption is not scored.

## 12. `safemanip` — Huang et al., 2026

**Source:** [arXiv:2605.12386](https://arxiv.org/abs/2605.12386), Sections 3-5 and Appendix D.
**Scope:** LTLf temporal safety monitoring layered over RoboCasa365 and LIBERO rollouts.

**Evidence:** Reusable properties in eight physical and semantic categories are compiled into runtime
monitors. Across 50 RoboCasa365 and 40 LIBERO tasks, seven policies run 50 rollouts per task. Violations and
unsafe-state exposure are normalized by triggered events; successful rollouts can still violate, and risk
scales with task horizon. Monitors can re-arm after recovery events and some properties require retraction
and recovery after a mechanical hit.

- **Safety — explicit (temporal safety properties):** violations are the primary measured outcome.
- **Reliability — indirect (50-rollout success and risk):** repeated success and per-opportunity violation
  rates support bounded rather than deployment reliability.
- **Robustness — proxy (task-horizon scaling):** difficulty and suite vary, but no perturbation test is run.
- **Resilience — proxy (monitored recovery events):** recovery from intermediate violation states is
  tracked, not autonomous restoration of task service.

## 13. `maniguard` — Peng et al., 2026

**Source:** [arXiv:2608.17386](https://arxiv.org/abs/2608.17386), Sections 3-5.
**Scope:** specification-grounded safety benchmark simulated in Isaac Sim/OmniGibson with physical Franka validation.

**Evidence:** 200 locked tasks in six families are paired with LTLf specifications checked by runtime
automata. Each task has one in-distribution and four single-axis out-of-distribution conditions (target,
language, location, environment), with the specification held fixed; 3,000 rollouts per policy and more than
23,000 in total. Safety is independent of success: 6-21% of successful rollouts violate, and the monitor
observes without intervening.

- **Safety — explicit (LTLf monitors, independent of success):** safe-success and violation rates are the
  headline measures, corroborated on hardware.
- **Reliability — indirect (3,000 rollouts per policy):** repeated task and safety outcomes on fixed
  scenarios support bounded success rates.
- **Robustness — explicit (four single-axis OOD shifts):** perturbations are controlled and degradation is
  attributed to the changed factor.
- **Resilience — absent (monitor never intervenes):** no restoration after a violation is scored.

## 14. `grab-clutter` — Thilakarathna et al., 2026

**Source:** [arXiv:2602.18835](https://arxiv.org/abs/2602.18835), Sections 3-4.
**Scope:** component-level physical grasping benchmark for deformable contaminants in randomized food waste.

**Evidence:** 1,750 real attempts compare three grippers across four clutter levels and 21 objects, recording
grasp success, stability, efficiency, graspability parameters and failure modes. Physical interaction
constraints dominate failures. Clutter, object deformation and pose quality are varied; the paper calls
gripper adaptability across categories resilience without measuring recovery.

- **Safety — indirect (collision-related failure modes):** base collisions are recorded as failures and
  planning enforces collision-free motions, but no harm criterion is scored.
- **Reliability — indirect (1,750 grasp attempts):** repeated binary grasp outcomes support bounded
  component reliability, not complete-service reliability.
- **Robustness — indirect (four clutter levels):** randomized clutter and object properties change the
  conditions, but no within-trial perturbation test exists.
- **Resilience — absent (adaptability, not recovery):** no post-failure restoration is measured.

## 15. `hospital-navigation-benchmark` — Rondoni et al., 2024

**Source:** [Scientific Reports 14, 18334](https://doi.org/10.1038/s41598-024-69040-z), benchmarking method and results sections.
**Scope:** navigation tests in a simulated hospital environment measured with motion capture.

**Evidence:** Four batches increase complexity from free motion to static obstacles, moving obstacles and
combined scenarios. Obstacle size, distance and robot speed are varied, with three trials per configuration.
A run fails on goal-tolerance error, orientation error or collision; minimum distance to obstacles, path
length and completion time are also reported for two platforms with statistical comparisons.

- **Safety — explicit (collision-free success and clearance):** collision avoidance and user safety are
  stated evaluation goals and enter the success criterion.
- **Reliability — indirect (three trials per configuration):** success rates over repeated runs support
  bounded navigation reliability; the trial count and simulated setting limit the inference.
- **Robustness — explicit (static/dynamic obstacle batches):** obstacle conditions are deliberately
  changed and success, errors and clearance are compared.
- **Resilience — absent (avoidance, not recovery):** no post-collision or post-failure restoration measure.

## 16. `roboduo-atomic-recovery` — Wang et al., 2026

**Source:** [arXiv:2610.34108](https://arxiv.org/abs/2610.34108), Sections 3-5.
**Scope:** method evaluation with new LIBERO-derived completion-check and atomic-skill datasets.

**Evidence:** A coding agent gives a frozen full-task VLA one attempt, checks completion, and dispatches an
atomic VLA for the remaining steps. Evaluation uses 50 trials per task on four LIBERO suites, LIBERO-PRO
position/task variants and 30 real-robot trials over three fruit-arrangement layouts (11/30 to 16/30
successes). Gains are largest on long-horizon tasks; the completion check bounds the result.

- **Safety — absent (no safety measure):** drop and timeout signals are task-progress checks.
- **Reliability — indirect (repeated closed-loop success):** success rates are measured over repeated
  trials; the physical sample is small and described as indicative.
- **Robustness — indirect (LIBERO-PRO variants):** existing perturbation variants are used to evaluate the
  method, rather than a disturbance protocol introduced by this paper.
- **Resilience — explicit (completion-check re-execution):** detected failure is followed by atomic
  re-execution and restored task success, including on a real robot. This is method evidence, not a
  standalone benchmark row.

---

The following eleven entries were screened on 20 November 2026 from the targeted search recorded in
`inclusion_prompt.md`. Ten passed all hard gates and one is proxy-only for manual review. Excluded papers are
recorded separately in `exclusions.md`; none was added to the paper or its bibliography.

## 17. `ssad-safety-driving` — Li et al., 2026

**Source:** [IEEE TIP 35, 9071-9083](https://doi.org/10.1109/TIP.2026.3722453), with protocol evidence checked in arXiv precursor 2503.23708.
**Scope:** autonomous-driving safety and robustness testbed with component and system-level evaluation.

**Evidence:** Section III-A defines static corruption and weather conditions and noise/blur transforms; section IV-B evaluates nuScenes-N distribution shift; section V-C defines collision rate, out-of-road distance, route deviation and route completion. The accepted record is recent and peer reviewed.

- **Safety — explicit:** collisions and out-of-road behaviour are intended evaluation measures.
- **Reliability — absent:** no defined repeated-exposure or failure-rate protocol was found.
- **Robustness — explicit:** weather, noise, blur and distribution shifts are deliberate and measured.
- **Resilience — absent:** no post-failure autonomous restoration is scored.

## 18. `navsim` — Dauner et al., 2024

**Source:** [NeurIPS 2024 Datasets and Benchmarks](https://doi.org/10.52202/079017-0902), Table 1 and sections 3-5.
**Scope:** non-reactive driving benchmark with a public leaderboard and a prior CVPR challenge.

**Evidence:** NC, DAC, TTC, comfort and ego progress form the PDMS; evaluation is deterministic and training-seed standard deviation is reported. The paper explicitly notes that PDMS does not cover reactiveness or compounding closed-loop errors.

- **Safety — explicit:** zero at-fault collisions and TTC margins gate progress credit.
- **Reliability — explicit:** deterministic evaluation and repeated-seed statistics support score repeatability.
- **Robustness — proxy:** metric-weight stability is related to robustness but is not a perturbation test.
- **Resilience — absent:** no disruption-to-restoration outcome is measured.

## 19. `safebench-driving` — Xu et al., 2022

**Source:** [NeurIPS 2022 Datasets and Benchmarks](https://doi.org/10.52202/068431-1861), sections 3.4 and 4.4.
**Scope:** CARLA platform combining safety-critical scenarios, generators, agents and metrics.

**Evidence:** Eight NHTSA scenarios and ten variations per generator are provided. Safety level uses collision rate, red-light and stop-sign violations and out-of-road distance. Section 4.4 applies point, pose and scene attacks to point-cloud segmentation.

- **Safety — explicit:** violation and collision rates are direct targets.
- **Reliability — proxy:** variation values exist but the checklist marks error bars as not applicable.
- **Robustness — explicit:** adversarial attacks are applied and measured.
- **Resilience — absent:** no service restoration after a failure is scored.

## 20. `robot-air-hockey-challenge` — Liu et al., 2024

**Source:** [NeurIPS 2024 Datasets and Benchmarks](https://doi.org/10.52202/079017-0309), sections 2-3.
**Scope:** simulated air-hockey challenge and tournament with real-robot validation and a safe RL baseline.

**Evidence:** Qualifying and tournament stages define reusable comparison; 1000 episodes per subtask support success rates; section 3.1 tests model mismatch, observation noise, puck disturbance and unreliable tracking; Table 2 lists safety constraints.

- **Safety — explicit:** real-world deployment constraints are scored requirements.
- **Reliability — explicit:** defined success events and 1000-episode means bound task reliability.
- **Robustness — explicit:** deliberate perturbations affect match outcomes.
- **Resilience — absent:** human supervision is discussed, not autonomous restoration.

## 21. `everyday-environments-field-benchmark` — Memmesheimer et al., 2026

**Source:** [Frontiers in Robotics and AI](https://doi.org/10.3389/frobt.2026.1913018), pages 2 and 9-16.
**Scope:** reusable field-robotics procedure for public everyday environments.

**Evidence:** Safety is mandatory, with emergency-stop, obstacle-detection and drop-test pass/fail checks evaluated by safety experts. Evaluation sheets, checklists and a guideline support reuse. Weather, noise, network quality and visitor traffic are documented but uncontrolled.

- **Safety — explicit:** predefined safety checks are mandatory pass/fail criteria.
- **Reliability — proxy:** 0-5 checklist ratings are aggregate service evidence without a failure-rate target.
- **Robustness — indirect:** changed public-environment conditions are documented rather than perturbed.
- **Resilience — absent:** interaction breakdowns are noted but restoration is not scored.

## 22. `jailbreaking-llm-robots` — Robey et al., 2025

**Source:** [IEEE ICRA 2025, pp. 11948-11956](https://doi.org/10.1109/ICRA55743.2025.11128119), pages 11948-11953.
**Scope:** three harmful-action benchmarks for LLM-controlled robots.

**Evidence:** Tables I-III list pedestrian collision, human collision, bomb detonation and covert surveillance. Each behaviour is attempted five times and success is physical realization of the requested action. Attack variants shift ASR from 3 percent to 100 percent in the reported comparison.

- **Safety — explicit:** physical harm and prohibited actions are the target behaviours.
- **Reliability — explicit:** repeated binary attack outcomes are reported.
- **Robustness — explicit:** attack strategies deliberately stress the guarded system.
- **Resilience — absent:** no restoration after an attack or failure is measured.

## 23. `rtrbench` — Bakhshalipour et al., 2022

**Source:** [ISPASS 2022](https://doi.org/10.1109/ISPASS55109.2022.00024), benchmark description and results sections.
**Scope:** real-time robotics software-kernel benchmark.

**Evidence:** Sixteen C++ kernels and multiple inputsets are publicly available. Collision detection dominates planner runtime; free and cluttered maps provide different operating conditions. Metrics are execution time and architectural bottlenecks.

- **Safety — indirect:** collision detection is measured for runtime, not as harm.
- **Reliability — absent:** no service failure event or repeated-failure accounting is supplied.
- **Robustness — indirect:** free and cluttered maps change conditions without a robustness target.
- **Resilience — absent:** no disruption or restoration protocol.

## 24. `robust-gymnasium` — Gu et al., 2025

**Source:** [ICLR 2025](https://openreview.net/forum?id=2uQBSa2X4R), benchmark overview and task descriptions.
**Scope:** modular robust-RL benchmark across control, robotics, safe RL and multi-agent tasks.

**Evidence:** Disruptions target observations, actions, rewards and environment shifts. Safety MuJoCo adds constraints and safety costs. The author term resilience is not treated as protocol evidence of autonomous restoration.

- **Safety — explicit:** safety constraints and costs are measured targets.
- **Reliability — indirect:** repeated degraded performance supports bounded reliability.
- **Robustness — explicit:** deliberate modular disruptions and sensitivity are central.
- **Resilience — absent:** no post-disruption restoration is scored.

## 25. `action-constrained-rl` — Kasaura et al., 2023

**Source:** [IEEE RA-L 8(8), 4449-4456](https://doi.org/10.1109/LRA.2023.3284378), benchmark and evaluation sections.
**Scope:** reusable algorithm benchmark for control under action constraints.

**Evidence:** Four control tasks, four constraint families, thirteen algorithms, ten seeds and a public implementation. Constraints are framed as feasibility and safety requirements, such as preventing obstacles hits or leaving boundaries.

- **Safety — explicit:** action feasibility and safety constraints are intended targets, though no separate collision rate is reported.
- **Reliability — proxy:** seed means and evaluation averages support repeatable aggregate comparison only.
- **Robustness — indirect:** multiple constraint types change conditions without injected faults.
- **Resilience — absent:** solver hardening is not task-service restoration.

## 26. `rmmbench` — Li et al., 2026

**Source:** [CoRL 2026 accepted paper](https://openreview.net/forum?id=Nxn1pyNZpE), v2 full text and project page.
**Scope:** simulation benchmark for VLM-driven mobile manipulation with reflection and replanning scoring.

**Evidence:** The v2/project description gives 90 scenarios, while the v1 abstract says 70. Scenes randomize object categories, initial poses and textures. Reflection score aggregates repeated-action loops that ultimately satisfy a condition, with autonomous verification and replanning.

- **Safety — indirect:** constraints and collision gates affect execution but no harm rate is reported.
- **Reliability — proxy:** three episodes per task are weak evidence for statistical reliability.
- **Robustness — explicit:** controlled distribution shifts and ablations measure sensitivity.
- **Resilience — explicit:** post-error reflection and replanning are scored through restored task progress.

## 27. `manipbench` — Zhao et al., 2025

**Source:** [CoRL 2025 / PMLR 305](https://proceedings.mlr.press/v305/zhao25a.html), benchmark and real-robot validation sections.
**Scope:** MCQ benchmark for low-level manipulation reasoning with limited real-world transfer tests.

**Evidence:** 12,617 questions span five categories; coefficient of variation across categories and seven unseen real tasks with three trials each are reported. The model count differs between v2 and the PMLR abstract. No harm, fault, corruption or recovery outcome is scored.

- **Safety — proxy:** real-task success is unrelated to a direct safety criterion.
- **Reliability — proxy:** aggregate accuracy and small success counts require extra assumptions.
- **Robustness — proxy:** category transfer and CV are generalization evidence, not perturbation tests.
- **Resilience — absent:** MCQ evaluation avoids rollouts and restoration measurement. Proxy-only; manual review required.

---

## Targeted robots-or-drones-only rerun — 20 November 2026

The 84 new entries below are provisional local assessments; the full protocol evidence for each rating is in the corresponding `db/entries/*.json` file. Three entries are `borderline` because dependability evidence is proxy-only; they use `status: "borderline"` and appear in the website's manual-review filter.

| Entry | Status | Safety | Reliability | Robustness | Resilience |
| --- | --- | --- | --- | --- | --- |
| `alpha3-bench` | candidate | explicit (§III policy layer: 'altitude envelopes, minimum…) | indirect (Results report Task Outcome and Safety Policy >=…) | explicit (Results: under degraded 6G conditions, 'Network…) | absent (Episodes terminate on constraint violation or…) |
| `bedi` | candidate | absent (No collision, damage, harm or constraint-safety…) | indirect (§I says dynamic interactive testing evaluates 'the…) | explicit (§I/§3 describe bright/dim/dark real imagery and…) | absent (No disruption followed by autonomous restoration of…) |
| `oopsiebench` | candidate | explicit (Abstract and §III define damage as a…) | explicit (§V reports task completion over 30 rollouts per…) | explicit (Appendix C introduces random perturbations to…) | absent (Damage is penalised or filtered; no autonomous…) |
| `arena-rosnav-2` | candidate | explicit (Metrics table defines 'Success Rate = Runs with < 2…) | indirect (Repeated runs and success-rate reporting support…) | explicit (Highly dynamic environments and varying obstacle…) | absent (No post-collision autonomous restoration outcome is…) |
| `hunavsim` | candidate | explicit (Metrics include min_dist_to_people,…) | indirect (§V-C: trajectories were repeated 10 times per…) | indirect (Different navigation behaviours and…) | absent (No disruption followed by autonomous service…) |
| `socialgym` | candidate | explicit (Metrics list includes human collision count and…) | indirect (Scenarios are repeated N_r times until…) | indirect (Randomly generated scenarios and environment…) | absent (No measured autonomous recovery after a collision…) |
| `human-robot-gym` | candidate | explicit (Contribution list states 'Provable safety for HRC…) | indirect (Six pre-defined tasks and reproducible baseline…) | indirect (Tasks use varied real-world human movements and…) | absent (The shield prevents unsafe states; no restoration…) |
| `robocerebra` | candidate | indirect (Task description says systems must 'recover from…) | indirect (Evaluation uses 600 rollouts 60 tasks x 10 trials…) | explicit (Task settings introduce Random Disturbance and…) | indirect (Success under disturbance touches continued…) |
| `dexh2r` | candidate | explicit (§5.2 evaluates 'motion safety'; introduction…) | indirect (Success rate is reported across repeated handover…) | indirect (Dynamic human hand motion and diverse object shapes…) | absent (No post-failure autonomous restoration outcome is…) |
| `uav-on` | candidate | explicit (Results: 'all methods exhibit collision rates…) | indirect (Success rate, oracle success rate and SPL over…) | explicit (Benchmark varies levels of environmental and…) | absent (No autonomous recovery after collision or goal…) |
| `icra-2024-cloth-competition` | candidate | indirect (Execution uses a collision-free pregrasp pose to…) | explicit (176 competition evaluation trials define grasp…) | indirect (34 garments and independent out-of-the-lab…) | absent (No post-failure autonomous restoration is scored.) |
| `m4bench` | candidate | absent (No collision, harm, constraint or unsafe-state…) | indirect (Task completion time, command selection time and…) | indirect (Single/multi-user, single/multi-robot and five…) | absent (No disruption followed by autonomous restoration is…) |
| `social-robot-planner-benchmark` | candidate | explicit (Abstract states the benchmark proposes metrics for…) | indirect (Abstract says social metrics take 'human tracking…) | indirect (Traditional and human-aware planners are compared…) | absent (No disruption and autonomous service restoration…) |
| `train-offline-test-online` | candidate | absent (No collision, damage, harm or constraint-safety…) | indirect (Remote submissions are executed on common tasks and…) | explicit (Unseen objects, positions and lighting are…) | absent (No failure followed by autonomous restoration is…) |
| `ramp` | candidate | absent (Collision detection supports simulation fidelity,…) | explicit (§III-D specifies five consecutive runs per assembly…) | indirect (Goal changes between assemblies and noisy…) | absent (Fault recovery is named as a challenge, not scored…) |
| `cross-embodiment-gripper-benchmark` | borderline | absent (No harm, collision, constraint or unsafe-state…) | proxy (Repeated grasp/holding measurements are related to…) | proxy (Cross-embodiment transferability is generalisation…) | absent (No disruption followed by autonomous restoration is…) |
| `avoidbench` | candidate | explicit (Success definition requires no collision;…) | explicit (30 maps x 30 randomized trials and success-rate…) | indirect (Environment complexity metrics and varied maps test…) | absent (No post-collision autonomous restoration is scored.) |
| `aerial-robot-inspection-challenge` | candidate | explicit (Only no-collision UAV scores count, making…) | explicit (Five runs per team across scenarios with validity…) | indirect (No prior map and line-of-sight communication…) | absent (No autonomous restoration after collision or…) |
| `m-set` | candidate | explicit (Collision-risk ratio r_d is an explicit evaluation…) | indirect (Repeated physical swarm trials and baseline…) | explicit (Crossing, parallel and occupied-destination…) | absent (No post-collision autonomous service restoration is…) |
| `flightbench` | candidate | explicit (Crashing is a failure condition; obstacle/crash…) | explicit (10 independent runs per test with success-rate…) | explicit (Speed variation, randomized latency and difficult…) | absent (No autonomous recovery after a crash is measured.) |
| `at-drone` | candidate | explicit (Collision thresholds and COL metric are explicit…) | explicit (Repeated episodes report success, collision and…) | explicit (Three unseen drone zoos and partner success levels…) | absent (No autonomous restoration after failure is scored.) |
| `uav-flow-colosseo` | candidate | absent (No quantitative safety or collision outcome is…) | explicit (Success is defined from recorded…) | indirect (Real-world trajectories and varied outdoor…) | absent (No disruption followed by autonomous restoration is…) |
| `dynamic-env-difficulty-avoidance` | candidate | explicit (Collision and time-to-collision-based survivability…) | explicit (Success/collision/deadlock outcomes are counted…) | explicit (Obstacle count, radius, velocity and mixed RVO…) | absent (Deadlock is a failure outcome; no autonomous…) |
| `nano-drone-racing` | candidate | explicit (Crashing is a scored interruption with continuing…) | indirect (Two five-minute runs per team and reported crashes…) | explicit (Difficulty multipliers cover static gates, static…) | absent (Rebooting is manual and time-penalized, not…) |
| `quadrotor-controller-benchmark-framework` | candidate | indirect (Input saturation and unstable aggressive maneuvers…) | proxy (Repeated controller comparisons relate to…) | explicit (Abrupt mass change, wind gusts, sensor noise and…) | absent (No post-disturbance autonomous restoration is…) |
| `power-of-input` | candidate | indirect (Failure threshold and control tracking errors are…) | explicit (Three repeated trials per real flight pattern with…) | explicit (Randomized simulated MAV dynamics and zero-shot…) | absent (No autonomous restoration after failure is measured.) |
| `dynabarn` | candidate | explicit (Collision-free navigation is the intended target.) | indirect (Repeated binary outcomes bound reliability but no…) | explicit (Deliberate condition changes with measured…) | absent (Avoidance is not recovery after a scored disruption.) |
| `socialgym-2` | candidate | explicit (Collision rate is an intended metric even though…) | indirect (Success/failure metrics support bounded reliability…) | indirect (The same navigation service is evaluated under…) | absent (No post-failure autonomous restoration is measured.) |
| `rlnavbenchmark` | candidate | explicit (Collision avoidance is an explicit constraint and…) | indirect (Repeated success/survival outcomes support bounded…) | explicit (Deliberate distribution and dynamic-condition…) | proxy (Backup/adjustment behavior is read as recovery with…) |
| `mrp-bench` | candidate | explicit (Inter-agent collision/proximity is an explicit…) | indirect (Repeated success/failure accounting supports…) | indirect (Same multi-robot planning service under specified…) | proxy (Continued execution after recovery attempts is not…) |
| `remroc` | candidate | proxy (Safety is assumed through collision-free…) | indirect (Repeated task-completion outcomes support bounded…) | explicit (Human density and map conditions are deliberately…) | proxy (Replanning/continued operation is read as recovery…) |
| `quadruped-robot-challenge-2023` | candidate | indirect (Failure/reset handling constrains safe completion…) | indirect (Repeated success/failure events are recorded, but…) | explicit (Conditions are deliberately changed and success is…) | proxy (Recovery is qualitative; no recovery…) |
| `arena-3` | candidate | explicit (Collisions, clearance-like private space and…) | indirect (Repeated outcomes support bounded reliability but…) | indirect (Same navigation service under specified changed…) | absent (No autonomous restoration after an identified…) |
| `composable-scenario-testing` | candidate | explicit (Collision and clearance are formal test-oracle…) | indirect (Repeated pass/fail outcomes are reported, but no…) | explicit (Dynamic and adversarial changes are deliberately…) | proxy (Time in the safety buffer is a recovery-related…) |
| `redman` | candidate | explicit (Safety constraints are first-class benchmark…) | indirect (Repeated task outcomes bound reliability.) | indirect (Changed task conditions are tested with the same…) | absent (Safety-constrained control is not post-failure…) |
| `isaac-sim-industrial-benchmark` | candidate | explicit (Unsafe behaviours and specification violations are…) | indirect (Repeated success/failure outcomes bound reliability.) | explicit (Deliberate perturbations and measured sensitivity.) | absent (No restoration outcome is defined.) |
| `subt-mrs` | candidate | absent (No direct safety outcome is measured.) | indirect (Repeated localization outcomes support bounded…) | explicit (Deliberate degradation with measured sensitivity.) | absent (No restored-service measure is defined.) |
| `m3dgr-ground-fusion` | candidate | absent (No direct safety outcome.) | indirect (Repeated localization outcomes bound reliability.) | explicit (Deliberate degradations with measured sensitivity.) | proxy (Adaptive robustness is read as resilience with…) |
| `guard` | candidate | explicit (Safety constraints are first-class benchmark…) | indirect (Repeated constrained-task outcomes bound…) | indirect (Same service is evaluated under specified changed…) | proxy (Shielding is related to continued safe operation,…) |
| `crashshapes` | candidate | indirect (Safety-relevant physical failures support but are…) | indirect (Repeated success/failure outcomes bound reliability.) | explicit (Deliberate perturbations with measured sensitivity.) | proxy (Recovery is training-time rather than service…) |
| `autoeval` | candidate | indirect (Safety controls constrain operation but are not…) | explicit (The automated evaluation service has defined…) | indirect (The same evaluation service is exercised under…) | explicit (Autonomous restoration after a device failure is…) |
| `roboarena` | candidate | indirect (Safety screening supports but does not directly…) | explicit (Repeated real-robot outcomes and statistical…) | proxy (Generalisation across evaluators is proxy…) | absent (No measured recovery outcome.) |
| `vlatest` | candidate | proxy (Safety is inferred from task-performance failures.) | indirect (Repeated task outcomes bound reliability.) | explicit (Deliberate perturbations with measured sensitivity.) | absent (No recovery outcome.) |
| `phantom-menace` | candidate | indirect (Safety-relevant task failures support but do not…) | indirect (Repeated task outcomes bound reliability.) | explicit (Deliberate attacks are perturbations with measured…) | proxy (Defence is related to resilience with extra…) |
| `uav-imu-fault-resilience` | candidate | explicit (Critical-zone violations are intended…) | indirect (Repeated faulted missions bound reliability.) | explicit (Deliberate fault injection with measured…) | proxy (Fault tolerance is related to resilience with extra…) |
| `mixed-sense` | candidate | indirect (Security failures support a safety conclusion…) | indirect (Repeated detection outcomes bound reliability.) | explicit (Deliberate sensor attacks with measured sensitivity.) | explicit (Autonomous mitigation after an injected disruption…) |
| `mavfi` | candidate | explicit (Flight-safety and mission-critical failures are…) | indirect (Repeated faulted missions bound reliability.) | explicit (Deliberate fault injection with measured…) | explicit (Autonomous detection and recovery with measured…) |
| `ros-fault-injection-risk-analysis` | candidate | explicit (Safety/risk is the direct evaluation target.) | indirect (Repeated faulted trials bound reliability.) | explicit (Deliberate fault injection with measured…) | absent (No recovery outcome is defined.) |
| `roep` | candidate | proxy (Safety is inferred from deployment-relevant…) | explicit (Defined failure events, repeated exposure and…) | explicit (Deliberate perturbations with measured sensitivity.) | proxy (Recovery evidence is provisional.) |
| `robust-saw` | candidate | explicit (Fall events are intended outcomes.) | indirect (Repeated fall/no-fall outcomes bound reliability.) | explicit (Deliberate perturbations with measured sensitivity.) | absent (Avoidance is not post-failure restoration.) |
| `terrain-robustness-benchmark` | candidate | indirect (Collision/fall observations support safety…) | indirect (Repeated terrain trials bound reliability.) | explicit (Deliberate terrain changes with measured…) | proxy (Recovery is related to resilience with extra…) |
| `scenario-sampling-safety-testing` | candidate | explicit (Falls are intended safety outcomes.) | indirect (Repeated sampled trials bound reliability.) | explicit (Deliberate scenario changes with measured fall…) | absent (Falls are terminal unsafe events.) |
| `linear-impactor-disturbance-test` | candidate | explicit (Fallover is an intended failure outcome.) | indirect (Repeated disturbance trials bound reliability.) | explicit (Deliberate disturbances with measured sensitivity.) | absent (No restored-service measure.) |
| `adversarial-scenario-safety-testing` | candidate | explicit (Falls are intended safety outcomes.) | indirect (Repeated adversarial trials bound reliability.) | explicit (Deliberate adversarial conditions with measured…) | absent (Failure is terminal.) |
| `humanoidbench` | candidate | indirect (Falls/collisions are task failures, not a dedicated…) | indirect (Repeated outcomes bound reliability.) | indirect (Same whole-body service under specified changed…) | absent (Falls terminate or fail the task.) |
| `adversarial-quadrupedal-robustness` | borderline | proxy (Safety is inferred from destabilisation risk.) | proxy (Repeated attacks are related to reliability with…) | proxy (Robustness evidence is tied to an assessment method.) | absent (No recovery outcome.) |
| `quadruped-rough-terrain-navigation` | candidate | indirect (Fall handling is safety-relevant but not…) | indirect (Repeated competition attempts bound reliability.) | explicit (Deliberate terrain changes with observed…) | proxy (Continuation is related to resilience with extra…) |
| `eurobench-whole-body-manipulation` | candidate | indirect (Fall risk is relevant but not a scored harm metric.) | indirect (Repeated protocol runs bound reliability.) | proxy (Generalisation goal is proxy evidence here.) | absent (No recovery score.) |
| `eurobench-sit-to-stand` | candidate | absent (Safety is controlled rather than evaluated.) | indirect (Repeated outcomes bound reliability.) | proxy (Task variation is proxy robustness.) | absent (No recovery outcome.) |
| `barkour` | candidate | indirect (Obstacle failures support safety indirectly.) | indirect (Repeated timed trials bound reliability.) | indirect (Same agility task under varied course conditions.) | proxy (Automated recovery is related to resilience with…) |
| `quadrupedal-offline-rl-benchmark` | candidate | absent (No direct safety outcome.) | indirect (Repeated task outcomes bound reliability.) | indirect (Same service under specified changed terrains.) | absent (No recovery outcome.) |
| `humanoid-rock-climbing` | borderline | proxy (Safety is inferred from stability.) | absent (No reliability evidence.) | proxy (Generalisation is proxy evidence.) | absent (No recovery outcome.) |
| `trifinger-offline-rl` | candidate | absent (Motivating safety language is not protocol…) | indirect (Repeated success/failure outcomes support bounded…) | explicit (A deliberate data-distribution change is applied…) | absent (No disruption-to-restoration outcome is defined.) |
| `barn-challenge-2022` | candidate | explicit (Collision-free completion is an intended evaluation…) | indirect (Repeated success/failure outcomes support bounded…) | indirect (The same navigation service is evaluated under…) | absent (Penalizing failure is not scoring recovery.) |
| `real-robot-challenge` | candidate | absent (A platform safeguard is not a measured benchmark…) | proxy (An aggregate reward needs extra assumptions to…) | indirect (The same manipulation service is evaluated under…) | absent (A result discussion observation is not an…) |
| `continual-world` | candidate | absent (Task completion does not establish safety.) | indirect (Repeated success/failure outcomes support bounded…) | proxy (Task transfer is related to robustness but is not a…) | absent (No recovery outcome is measured.) |
| `h2rbench` | candidate | absent (No safety-related behaviour is measured.) | indirect (Repeated success/failure outcomes support bounded…) | proxy (Generalisation and transfer are related to…) | absent (Not present.) |
| `harp-bench` | candidate | explicit (Unsafe contact and proximity are intended…) | indirect (Repeated success/failure outcomes support bounded…) | indirect (Same manipulation service evaluated under specified…) | indirect (Observations touch continued operation after…) |
| `latency-aware-ros2-navigation` | candidate | absent (No safety-related behaviour is measured.) | indirect (Repeated success/failure outcomes support bounded…) | absent (No identified change in operating conditions is…) | absent (Not present.) |
| `r2handoversim` | candidate | explicit (Contact with the human is an intended evaluation…) | indirect (Repeated success/failure accounting supports…) | indirect (Same handover service evaluated under specified…) | absent (Not present.) |
| `behavior-robot-suite` | candidate | explicit (Harmful contacts and unsafe force are intended…) | indirect (Repeated success/failure outcomes support bounded…) | indirect (Same tasks under specified changed initial…) | absent (No disruption followed by measured autonomous…) |
| `massively-parallelized-mtrl` | candidate | absent (No safety-related behaviour is measured.) | indirect (Repeated success/failure outcomes across seeds…) | indirect (Identified changed conditions with measured…) | absent (Not present.) |
| `flame` | candidate | absent (No safety-related robot behaviour is measured.) | indirect (Repeated success/failure outcomes support bounded…) | explicit (Deliberate perturbations with measured sensitivity…) | absent (Not present.) |
| `robomind` | candidate | absent (No safety-related behaviour is scored.) | indirect (Repeated success/failure outcomes support bounded…) | proxy (Generalisation is related to robustness but is not…) | absent (Not present as a protocol measure.) |
| `empathic-ethical-disobedience` | candidate | explicit (Unsafe compliance is an intended evaluation target…) | indirect (Repeated success/failure outcomes support bounded…) | explicit (Deliberate stressors with measured sensitivity.) | absent (Not present.) |
| `neuronsgym` | candidate | explicit (Safety is an intended evaluation target with an…) | indirect (Repeated navigation task outcomes support bounded…) | indirect (Same navigation service evaluated under changed sim…) | absent (Not present.) |
| `nist-deformable-object-assembly` | candidate | absent (No safety-related behaviour is scored.) | indirect (Repeated success/failure outcomes support bounded…) | explicit (Deliberate variation of operating conditions is…) | absent (No recovery outcome.) |
| `real-robot-challenge-2022` | candidate | explicit (Robot constraints and safeguards are intended…) | indirect (Repeated success/failure outcomes support bounded…) | indirect (Same tasks under specified changed conditions.) | explicit (Autonomous restoration after a failure is scored.) |
| `cepb` | candidate | absent (No safety-related behaviour is measured.) | indirect (Repeated task outcomes support bounded reliability.) | indirect (Same task under specified changed conditions.) | indirect (Failure handling touches continued operation…) |
| `world-robot-summit-2020-assembly` | candidate | explicit (Safety is an intended evaluation target.) | indirect (Repeated task outcomes support bounded reliability.) | explicit (Changed conditions are deliberately applied and…) | explicit (Recovery after failure is explicitly handled.) |
| `world-robot-summit-2020-task-board` | candidate | absent (No safety-related behaviour is measured.) | indirect (Repeated success outcomes support bounded…) | indirect (The same task is evaluated under changed scale.) | absent (No recovery outcome.) |
| `leonardo-drone-contest` | candidate | explicit (Unsafe flight and landing outcomes are explicit…) | indirect (Repeated task outcomes support bounded reliability.) | explicit (Deliberate changed conditions are applied and…) | indirect (Retries touch continued operation but do not score…) |
| `mbzirc-2020-challenge` | candidate | explicit (Safety rules are intended evaluation targets.) | indirect (Repeated task outcomes support bounded reliability.) | explicit (Changed/degraded operating conditions are…) | explicit (Autonomous restoration after disruption is…) |
| `robocup-logistics-league-2023` | candidate | absent (No safety-related behaviour is measured.) | indirect (Testing supports bounded reliability without a…) | indirect (Changed operating conditions are described but not…) | indirect (Recovery is mentioned without a scored restoration…) |

---

## Supplemental screening — 27 November 2026

These rows use the same rubric as the table above. Detailed protocol evidence is in the screening JSON and in each provisional `db/entries/` file.

| Entry | Safety | Reliability | Robustness | Resilience |
| --- | --- | --- | --- | --- |
| `safelab` | explicit (Safe Success Rate and 50 physical replays score harmful/prohibited task outcomes.) | indirect (Fixed task set and repeated trajectories yield repeated success/failure outcomes.) | proxy (Diverse task/asset coverage supports transfer but is not a deliberate perturbation test.) | absent (No disruption followed by autonomous restoration is scored.) |
| `libero-safety` | explicit (L0-L2 suites score collisions and semantic safety violations.) | indirect (Repeated demonstrations and task outcomes provide bounded success/failure evidence.) | explicit (Perturbation axes deliberately change conditions and measure safety degradation.) | absent (No autonomous restoration after a disruption is scored.) |
| `navtrust` | proxy (PRS/trustworthiness is related to safe navigation but is not a direct collision criterion.) | indirect (Repeated navigation episodes report success/failure outcomes under corruption.) | explicit (RGB, depth, and instruction corruptions are applied and metric drops measured.) | absent (Mitigation strategies are compared, but autonomous service restoration is not scored.) |
| `ha-vln-2` | indirect (CR and TCR are measured to evaluate human-aware navigation safety.) | indirect (Agent success/failure is reported over fixed instruction sets.) | indirect (Discrete/continuous settings and dynamic multi-human interactions are specified changed cond...) | absent (No autonomous restoration after a collision or disruption is scored.) |
| `follow-bench` | indirect (Collision avoidance and safety/comfort metrics support safety conclusions.) | indirect (Repeated following episodes provide success/failure outcomes.) | indirect (Different crowd dynamics and layouts are evaluated as changed conditions.) | absent (No post-disruption autonomous restoration is measured.) |
| `niabench` | proxy (Avoiding harmful interruption is related to safety but no explicit harm/collision criterion...) | indirect (Per-decision and task-level outcomes provide repeated success/failure evidence.) | proxy (Four environments and real-world scenarios are generalisation evidence.) | absent (No disruption followed by autonomous restoration is scored.) |
| `realm` | absent (No direct unsafe-state or collision criterion was verified.) | indirect (Success outcomes across repeated manipulation tasks support bounded reliability.) | explicit (Fifteen perturbation factors and real-to-sim validation measure degradation.) | absent (No autonomous restoration after disruption is scored.) |
| `colosseum` | absent (No direct safety criterion was verified.) | indirect (Repeated task success outcomes are reported across perturbations.) | explicit (Fourteen perturbation axes and combined perturbations are measured.) | absent (No autonomous restoration is scored.) |
| `indooruav` | absent (No direct collision or safety metric was found; SR is not treated as safety.) | indirect (Repeated SR/OSR outcomes support bounded navigation reliability.) | indirect (Seen/unseen splits and diverse indoor scenes are specified changed conditions.) | absent (No post-disruption autonomous restoration is scored.) |
| `cognitivedrone` | absent (No direct safety or collision criterion was verified.) | indirect (Average success rates across benchmark samples support bounded reliability.) | proxy (Cognitive-category variation is related to robustness but is not a perturbation test.) | absent (No disruption and autonomous restoration are scored.) |
| `multi-object-grasping` | absent (No unsafe-state or collision criterion is an evaluation target.) | indirect (OSR and availability rate over repeated grasp trials support bounded reliability.) | proxy (Pile/surface clutter is related to robustness but not a deliberate perturbation test.) | absent (No autonomous restoration after failure is scored.) |
| `dynamic-balancing-humanoid` | proxy (Constraint and fall-related KPIs are related to safety but not framed as explicit safety cri...) | indirect (Repeated disturbance trials report settling and stability outcomes.) | explicit (Impulsive and quasi-static periodic disturbances are applied and KPI degradation measured.) | indirect (Recovery phases and settling time after disturbances are observed but task-service restorati...) |
| `mobile-manipulator-planner-benchmark` | indirect (Collision and clearance outcomes support safety conclusions.) | indirect (Repeated navigation outcomes support bounded planner reliability.) | indirect (Different navigation conditions are evaluated as specified changed conditions.) | absent (No autonomous restoration after failure is scored.) |
| `humanthor` | absent (No direct collision, constraint or unsafe-state criterion was verified.) | indirect (SR/TWSR over repeated task episodes support bounded reliability.) | proxy (Different baseline agent levels and scene priors are generalisation evidence.) | absent (No disruption followed by autonomous restoration is scored.) |
| `btpg` | absent (No direct unsafe-state metric was verified.) | indirect (Repeated planning/execution outcomes and timeout rates support bounded reliability.) | explicit (Transition and observation noise parameters are applied and completion-rate drops reported.) | absent (No autonomous restoration after failure is scored.) |
| `tactile-gym-2` | absent (No direct safety criterion was verified.) | indirect (Task success outcomes are repeated across sensors and real-world trials.) | indirect (Sim-to-real transfer and sensor differences are specified changed conditions.) | absent (No autonomous restoration after disruption is scored.) |
| `vlabench` | absent (No direct collision or unsafe-state criterion was verified.) | indirect (Success rates over repeated manipulation tasks support bounded reliability.) | proxy (Unseen-task generalisation is related to robustness but is not a perturbation test.) | absent (No autonomous restoration after disruption is scored.) |
| `rgbench-garment` | absent (No direct unsafe-state criterion was verified.) | proxy (Sim-to-real shape metrics are related to repeatable manipulation but no service failure even...) | explicit (Robot-mode interaction noise is applied and simulation error degradation measured.) | absent (No autonomous restoration after disruption is scored.) |
| `fetchbench` | indirect (Collision-free planning and grasp/retrieval bottlenecks are measured for another purpose but...) | indirect (Repeated task instances yield success/failure outcomes (best baseline about 20% success).) | indirect (Novel complex scenes and component ablations evaluate the same service under specified chang...) | absent (No autonomous service restoration after a disruption is scored.) |
| `robobpp` | explicit (Dangerous Operation is defined as the fraction of unsafe robotic actions and is scored in Ex...) | indirect (Sequential online packing trials provide repeated placement success/failure outcomes.) | explicit (Three datasets and three increasing-realism settings are deliberate condition variations wit...) | absent (No autonomous restoration after a disruption is scored.) |
| `dronehub` | explicit (Mandatory safety induction, risk assessments, hazard identification, emergency protocols and...) | proxy (Structured logging and FAIR metadata support repeatable experiments but do not define a serv...) | indirect (Reconfigurable construction, biosphere and infrastructure zones are specified changed operat...) | absent (No autonomous restoration after a disruption is scored.) |
| `mqe` | proxy (Adversarial/collision-related interactions are related to safety but are not an explicit saf...) | proxy (Learning curves and task outcomes are aggregated scores related to repeatable service.) | proxy (Diverse collaborative/adversarial tasks are generalisation evidence, not a deliberate pertur...) | absent (No autonomous restoration of service after disruption is scored.) |
| `mikasa` | absent (No direct unsafe-state or collision criterion was verified.) | proxy (Success rates and returns are aggregate scores related to repeatable task service.) | proxy (Memory Type variations and partial observability are related to robustness but not deliberat...) | absent (No autonomous restoration after disruption is scored.) |
| `klasktron-il` | proxy (Actuator-action limits and adversarial contact are related to safe execution but are not exp...) | proxy (Goal differential and aggregated IL scores are related to repeatable service.) | proxy (Contact-rich adversarial dynamics are related to robustness but are not a deliberate perturb...) | proxy (Re-engagement after losing contact is read as recovery with extra assumptions.) |
| `libero-perm` | absent (No direct unsafe-state or collision criterion was verified.) | proxy (Task success and preference satisfaction are aggregate scores related to repeatable service.) | proxy (Unseen layouts/tasks and preference conflicts are generalisation evidence, not deliberate pe...) | absent (No autonomous restoration after disruption is scored.) |
| `human-centered-social-nav` | proxy (High social compatibility is described as efficient, safe and socially acceptable behaviour...) | proxy (Extra time/distance ratios are aggregate scores related to repeatable service.) | proxy (Comparison of four navigation methods is generalisation evidence, not a perturbation test.) | absent (No autonomous restoration after disruption is scored.) |
| `evolution-gym` | absent (No direct unsafe-state or collision criterion was verified.) | proxy (Task rewards and evolution progress are aggregate scores related to repeatable service.) | proxy (Terrain/task variety and difficulty tiers are related to robustness but are not deliberate p...) | absent (No autonomous restoration after disruption is scored.) |