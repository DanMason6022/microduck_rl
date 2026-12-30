# Research lab notebook

Record dated observations, hypotheses, commands, actual results, interpretations, uncertainties and next steps. Leave pending facts explicitly unverified.

## 2026-12-30 — Initiation and control fundamentals

### Project context

- Independent Microduck hobby research, approached as a Master's-style investigation of locomotion, RL and sim-to-real workflows.
- Hardware: MacBook Pro M4 Max with 48 GB unified memory. VS Code and Git already in use. Physical Microduck purchased, expected March 2027.
- The researcher reads Python/Git/NumPy but needs practice writing code from scratch, and is new to PyTorch, PID and RL internals.
- Preferred architecture: CPU MuJoCo for local inspection and policy rehearsal; official mjlab/MuJoCo Warp training in a remote CUDA environment through Hugging Face Jobs; Isaac Lab later. Actual dependencies and versions still need verification.

### Completed conceptual assessment (not a practical implementation)

The researcher correctly:
- Identified joint states/actuator positions, cameras, force/torque sensing and IMU/gyroscopic information as possible observation sources.
- Recognized that two robots at the same pose but moving differently should not necessarily receive the same action and that the goal matters.
- Learned that angular velocity, available from a gyroscope, can distinguish body motion without relying on previous commands alone; a history can still be useful when observations are incomplete.
- Distinguished position error and angular velocity, and understood that a proportional-only controller cannot tell motion direction from identical positions.
- Calculated zero commanded torque at the target with a P controller, recognized continued motion due to inertia, and explained derivative torque as opposing motion.
- Calculated approximately +1.4 Nm for the illustrative PD case below.

The discussion clarified that both P and PD are negative feedback; underdamping is not synonymous with negative feedback. For an idealized joint with fixed target,

```text
tau = Kp * (theta_target - theta) - Kd * theta_dot
tau = 5 * (0 - 0) - 2 * (-0.698) = +1.396 Nm
```

Here angle is in radians, angular velocity in rad/s, Kp in Nm/rad and Kd in Nm·s/rad. The example has a target/current angle of 0 degrees and a velocity of -40 degrees/s (-0.698 rad/s). The positive commanded torque opposes the motion; no actual motor test has been performed. Damping acts before and during target crossing, not only afterward.

**Assessment:** Sufficient introductory PD understanding to start Phase 1.1's practical exercise. Gain tuning, model-specific actuators, PyTorch and RL remain to be learned. Revisit critical damping, external loads, saturation and timing during experiments.

### Git and environment status (reported, not independently verified)

- Upstream: https://github.com/pollen-robotics/microduck_rl
- Existing personal fork: user intends to retain it, use its synced `develop` baseline and preserve `main` plus `phase-1c-changing-training-weights` from earlier exploration. Origin URL previously discussed: https://github.com/DanMason6022/microduck_rl.git — confirm locally.
- User reports updating `develop` so it should match upstream; no SHA or comparison has yet been checked.
- Older local clone exists; user intends a fresh clone instead of inheriting old dependencies. Suggested retaining the old folder in the Bin or an archive until the new environment works.
- Proposed new local branch: `research/phase-1`; not yet confirmed created.
- Tool version output, fresh clone, dependencies, current branch, upstream remote, model paths and training status are **not verified**.
- No cloud GPU jobs, experiments or repository edits have been performed in this chat.
- Earlier discussion used a 15-DoF description; upstream documentation excerpts described different servo counts for runtime and training model. Do not assume equality: inspect the pinned model and actual hardware revision, distinguish actuated joints from free/passive DoF and policy action dimensionality.

### First practical session — next action

Run the following read-only diagnostics in VS Code's integrated terminal (missing commands are informative):

```bash
uname -m
python3 --version
git --version
uv --version
brew --version
```

If already in the newly cloned repository, also run:

```bash
git status --short --branch
git remote -v
git branch -a
git log -1 --oneline
```

Record the output and check whether the local clone is fresh and whether `develop` is identical to upstream. Then agree on creating the research branch and the minimal macOS environment. Do not assume `uv sync` succeeds on Apple Silicon: inspect the actual dependency manifest first. No cloud spend or training yet.

### Parking lot (future ideas, not current tasks)

- Isaac Lab / cross-simulator comparisons.
- Backlash, BAM actuator models, domain randomization and latency sensitivity.
- Perception and camera-based locomotion.
- Original gaits, tricks and recovery behaviors.
- Hardware changes only if a justified, safe research objective emerges.

---

## Session entry template

### 2026-12-30 — Phase 1.1 repository and tool verification

- **Current phase/milestone:** Phase 1.1 — local development and model inspection.
- **Git branch and commit:** `develop` at `5cb94ac14fdaeca0e0e2b20e076b18761db0aaf`.
- **Working tree:** no tracked modifications; `research/` is untracked. No branch was created.
- **Clone provenance:** researcher confirmed this checkout is a fresh clone of the existing personal fork.
- **Remotes:** `origin` is `https://github.com/DanMason6022/microduck_rl.git`; no `upstream` remote is configured. A read-only `git ls-remote` check of official `pollen-robotics/microduck_rl` `develop` returned the same SHA, so the checked-out fork baseline matches official upstream at the time of this check.
- **Branches visible locally:** `develop`, `origin/develop`, `origin/main`, and `origin/phase-1c-changing-training-weights`.
- **Local tools:** macOS `arm64`; Python `3.13.7` is the default `python3`; Git `2.51.0`; uv `0.12.9`; Homebrew `6.0.21`.
- **Python compatibility evidence:** `pyproject.toml` requires Python `>=3.12,<3.13`, and `uv.lock` targets `==3.12.*`. uv lists an installed managed CPython `3.12.14` for macOS arm64. No repository `.venv` exists. No packages were installed and no environment was created.
- **Commands/evidence:** `uname -m`; tool version checks; Git status, remotes, branches, log, refs and ancestry checks; read-only `git ls-remote`; inspection of `pyproject.toml` and `uv.lock`.
- **Interpretation and limitations:** the default Python 3.13 does not satisfy the repository's declared interpreter range. Python 3.12.14 is available to use for an isolated environment. Matching the official SHA proves current commit alignment, but this checkout's provenance as a fresh clone is not independently established. The official upstream URL has not been added as a remote.
- **Unresolved issues / decisions:** decide whether to add the official upstream remote and create `research/phase-1`; inspect whether the existing research notes should be committed after review. Determine the minimal local CPU MuJoCo environment from the pinned project files before installation.
- **Next small assignment:** select Python 3.12.14 for a project-local environment, then inspect its resolved interpreter and dependency plan before syncing anything.
- **Changes/artifacts:** this notebook entry only; research files remain untracked. No code, dependencies, branches, commits or remote configuration changed.

### 2026-12-30 — Python environment and CPU inference dependency review

- **Current phase/milestone:** Phase 1.1 — local development and model inspection.
- **Git branch and commit:** `develop`, `5cb94ac14fdaeca0e0e2b20e076b18761db0aaf`.
- **Environment:** researcher created `.venv` with `uv venv --python 3.12.14`; verified `uv run --no-sync python --version` prints `Python 3.12.14`. No packages were installed.
- **Dependency dry run:** `UV_CACHE_DIR=/tmp/microduck-uv-cache uv sync --dry-run --locked` resolved 154 packages and reported 126 to download/install. It would install the project, PyTorch 2.9.1, mjlab 1.3.0, warp-lang 1.12.0, MuJoCo 3.10.0, MuJoCo Warp 3.8.1, ONNX Runtime 1.24.4 and BAM from its pinned Git revision. Dry-run did not modify `.venv` or `uv.lock`.
- **Source review:** README documents CPU rehearsal with `scripts/infer_policy.py` and says macOS viewer launch uses `uv run mjpython ...`. The script imports NumPy, MuJoCo, `mujoco.viewer`, ONNX Runtime, and its default BAM path imports BAM plus `mjlab_microduck.bam_servos`. `pyproject.toml` declares Python `>=3.12,<3.13` and the full training/rehearsal dependencies. No separate minimal macOS environment is documented in the reviewed source.
- **Interpretation:** full `uv sync --locked` is the repository-documented locked setup and supports BAM-faithful CPU policy rehearsal, but it is a substantial 126-package install. A smaller setup may work for XML inspection or `--no-bam` inference, but its dependency closure and reproducibility have not been verified.
- **Unresolved / review decision:** choose between installing the documented full locked environment and investigating a smaller isolated CPU-only inference/viewing environment. No install was performed.
- **Next action:** review that tradeoff before installing dependencies; then verify the chosen environment and load the pinned model.
- **Evidence:** `README.md`; `scripts/infer_policy.py`; `src/mjlab_microduck/bam_servos.py`; `pyproject.toml`; `uv.lock`; uv dry-run output.

### YYYY-MM-DD — Short session title

### 2026-12-30 — Preserve research branch and restore upstream develop

- **Current phase/milestone:** Phase 1.1 — local development and model inspection.
- **Starting evidence:** clean worktree; `develop` and `origin/develop` at research commit `3c63962f0d0653e8dc21e3a1d753089060efc2be`; that commit's parent was the upstream baseline. No `research/phase-1` branch existed at session start.
- **Upstream verification:** read-only `git ls-remote` returned official `develop` SHA `5cb94acc14fdaeca0e0e2b20e076b18761db0aaf`. Earlier notes omitted one `c` in this SHA; this is the corrected full value.
- **Preservation:** created and pushed `research/phase-1` at `3c63962` before changing `develop`; verified its live GitHub ref points to the research commit.
- **Correction:** with researcher approval, reset local `develop` to the verified baseline and updated remote `develop` using `--force-with-lease=refs/heads/develop:3c63962f0d0653e8dc21e3a1d753089060efc2be`. Post-update checks confirmed local fork `develop` and official upstream `develop` both point to `5cb94acc14fdaeca0e0e2b20e076b18761db0aaf`.
- **Unaffected refs:** `main` remains `2a33a615e7839d2da18d61e737b00cb72c0cc44d`; `phase-1c-changing-training-weights` remains `740ab3da317fbed126297bee530d679137fcf272`.
- **Git concept:** branches are movable names pointing to commits. Creating `research/phase-1` at the research commit preserved it while allowing `develop` to point back to upstream. A normal push cannot move remote `develop` backward; the approved force-with-lease did so only if the remote still matched the expected research SHA, protecting against an intervening update.
- **Working state:** now on `research/phase-1`; status and this log entry are pending commit/push.
- **Next action:** commit and push the status/notebook correction, then resume the dependency-scope decision for local CPU MuJoCo.

- **Current phase/milestone:**
- **Question / hypothesis:**
- **Git branch and commit:**
- **Environment and simulator versions:**
- **Commands / configuration / code paths:**
- **Result and evidence:** (link to plots/logs/checkpoints; note exact test conditions)
- **Interpretation and limitations:**
- **Understanding check:** (researcher's explanation, misconceptions resolved)
- **Unresolved issues / decisions:**
- **Next small assignment:**
- **Commit / artifact references:**

## Experiment template (use once training or controlled testing begins)

- ID / date / researcher:
- Objective and hypothesis:
- Baseline ID and pinned commit:
- Task ID, simulator/backend, dependency versions, hardware flavor:
- Changed variable(s); controls:
- Training parameters, random seed(s), budget and runtime:
- Predeclared evaluation conditions and metrics:
- Checkpoint/hash, config and log location:
- Results (including failures):
- Alternative explanations / reproducibility issues:
- Conclusion and next experiment:
