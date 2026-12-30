# Research roadmap

**Version:** 2026-12-30  
**Current milestone:** Phase 1.1 — environment and model inspection  
**Primary objective:** Develop transferable expertise in legged/humanoid reinforcement learning using Microduck, from baseline reproducibility to original behaviors and validated sim-to-real transfer.

## Phase 1 — Environment and baseline pipeline

### 1.1 — Local development and model inspection (ACTIVE)

Research question: Can we establish a reproducible local simulation and explain how commands, actuators, physics and measured state interact?

- [ ] Verify macOS architecture, Python, Git, uv and Homebrew availability.
- [ ] Freshly clone the existing fork, verify remotes, and confirm the upstream baseline.
- [ ] Create a dedicated research branch and record the initial commit and dependency versions.
- [ ] Add research documentation and a small root AGENTS.md reference without overwriting upstream instructions.
- [ ] Create an isolated, macOS-compatible Python/MuJoCo environment. Do not blindly install the CUDA training stack on Apple Silicon.
- [ ] Identify the actual walking model and its assets in the checked-out revision.
- [ ] Load and visualize Microduck in MuJoCo; reproduce the launch from a clean environment.
- [ ] Inspect joint names, joint types, joint limits, actuators, sensor definitions, root/free joint and physics timestep.
- [ ] Write a small inspection script using a guided skeleton; distinguish qpos, qvel, controls, model parameters and physical degrees of freedom.
- [ ] Conduct a single-joint P/PD control experiment with a deliberately simplified setup; record position, velocity and torque versus time. Compare low/high damping, quantify overshoot and settling, and explain limitations of the model.
- [ ] Document setup and evidence in the lab notebook.

**Gate:** The researcher can explain model vs environment; actuated vs unactuated DoF; positions vs velocities vs torques; feedback; damping/overshoot; and the distinction between physics and control frequencies. A reproducible viewer and at least one documented experiment are demonstrated, not assumed.

### 1.2 — Baseline policy training and evaluation

Research question: Can we reproduce the official walking task, then quantify its performance without changing the task?

- [ ] Read task registration, default walking configuration, action/observation definitions and training instructions in the pinned source.
- [ ] Confirm Hugging Face Jobs workflow and logging/checkpoint persistence. Verify supported GPU environment, estimate costs and obtain approval before launching.
- [ ] Perform a short, bounded smoke test before a full baseline.
- [ ] Train the unchanged flat-ground velocity-tracking task (official example: `Mjlab-Velocity-Flat-MicroDuck`; verify ID at checkout).
- [ ] Save config, commit, seed, training curves, checkpoint and run metadata.
- [ ] Evaluate against a predetermined set of command scenarios and seeds; record tracking error, falls/survival, joint behavior and any useful actuator/energy metrics available.
- [ ] Export ONNX using the supported tool and verify observation ordering, normalization, action scaling and inference cadence.
- [ ] Rehearse the exported policy locally in CPU MuJoCo. Distinguish evaluation from training, and investigate any discrepancy.

**Gate:** Reproduce a baseline from recorded settings, explain the pipeline from observation to action to physics to next observation, interpret results beyond visual quality, and explain what ONNX export changes (and what it does not). Avoid claiming real-world validation before hardware tests.

## Phase 2 — Under the hood of reinforcement learning

Research question: How does PPO learn a locomotion policy from interaction?

- [ ] Define states, observations, actions, rewards, transitions, termination and commands; distinguish MDP from partial observability.
- [ ] Refresh necessary linear algebra, tensor shapes, batched operations and PyTorch through small exercises.
- [ ] Trace rollout collection, actor/critic inputs and outputs, value estimation, advantages, PPO objective and optimization in the actual implementation.
- [ ] Explain policy control frequency, observation preprocessing, action scaling and low-level actuator control.
- [ ] Inspect and log representative observations/actions; identify simulation-only information that may not transfer to the real robot.
- [ ] Review baseline curves and diagnose at least one failed or weak learning run.

**Gate:** Derive/describe each element of the training loop at the researcher's level, locate corresponding code, explain why a change affects learning, and complete a small supervised implementation task.

## Phase 3 — Feature and reward engineering

Research question: What observations, rewards and randomizations produce robust and physically plausible locomotion?

- [ ] Establish a reward inventory and sign/units/scale conventions.
- [ ] Form hypotheses and rebuild a minimal reward design from the stable baseline; beware reward hacking and missing termination incentives.
- [ ] Run controlled ablations (one change where practical) and repeat promising results across multiple seeds.
- [ ] Compare flat vs rough terrain and curricula only after flat-ground baseline is understood.
- [ ] Investigate domain randomization for friction, mass, actuation delay, voltage and backlash/BAM where supported.
- [ ] Measure tracking, survival, actuator limits, motion quality and robustness. Consider the trade-offs rather than maximizing a single training reward.

**Gate:** Defend reward and feature choices with data, demonstrate a fair comparison and identify failure modes and sim-to-real limitations.

## Phase 4 — Original behaviors

Research question: Can the researcher design a novel Microduck movement and training objective without copying an existing task?

- [ ] Define the behavior, success criteria, failure/termination conditions and feasibility.
- [ ] Derive observations, commands, actions, reward and curriculum from first principles.
- [ ] Implement and review a new task via guided, incremental code.
- [ ] Evaluate robustness against commands, initial conditions and disturbances.
- [ ] Compare with baseline and document failed approaches.
- [ ] Validate the deployment contract and only consider hardware trials after safety review.

**Gate:** Produce an evidence-backed, reproducible original behavior and explain design decisions independently.

## Hardware integration track — March 2027 onward (conditional on delivery)

Hardware is a parallel validation opportunity, not permission to skip the phase gates.

- [ ] Confirm delivered hardware revision, actual sensors/actuators, firmware, calibration and official commissioning instructions.
- [ ] Validate the manufacturer's safe reference behavior before experimental policies.
- [ ] Verify observation/action ordering, normalization, control rate, motor limits, emergency stop/fall protections and safe operating area.
- [ ] Use conservative, supervised tests and collect matched simulation and real data.
- [ ] Characterize discrepancies, test hypotheses and document limits of transfer.

## Provisional schedule

| Period | Proposed focus |
| --- | --- |
| January 2027 | Local simulation, model inspection, PD experiment; baseline training when ready |
| February 2027 | Baseline evaluation/export, PPO and observation/action fundamentals; controlled reward experiments if gates met |
| March 2027 | Safe commissioning and sim-to-real baseline if delivery and readiness permit |
| April onward | Reward/feature engineering, robust locomotion, original behaviors and transferable workflows |

The Isaac Lab ecosystem is deliberately postponed until after the native Microduck baseline. It will require a suitable remote NVIDIA environment and verified versions. Revisit as a cross-framework experiment, not an initial dependency.

## Evidence standards

Use held-out evaluation conditions/seeds where practical. Training reward alone is not an evaluation metric. Store small configs and summaries in Git, but keep large checkpoints/videos/raw logs in appropriate ignored or remote storage with provenance references. Do not commit secrets or use paid resources without approval.
