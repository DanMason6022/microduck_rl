# Research lab notebook

Record dated observations, hypotheses, commands, actual results, interpretations, uncertainties and next steps. Leave pending facts explicitly unverified.

### Cumulative expenditure ledger

| Date | Item | Additional cost (GBP) | Approval / evidence |
| --- | --- | ---: | --- |
| 2026-12-30 | Project baseline established; no paid services or metered operations initiated | £0.00 | Researcher set authorized additional expenditure to £0 |
| 2026-12-30 | Official public product/reference review and local visualisation implementation; AI usage within included entitlement | £0.00 | No paid service, metered API, cloud resource, credit, or storage service used |

**Cumulative additional project expenditure recorded: £0.00.** Existing subscription charges are not additional project expenditure; no upgrades, credits, top-ups, or metered AI usage were initiated as part of this project work.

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

### 2026-12-30 — Full locked environment installation and import verification

- **Current phase/milestone:** Phase 1.1 — local environment verification completed; stop before model inspection.
- **Git branch:** `research/phase-1`.
- **Environment:** existing project `.venv`, Python 3.12.14.
- **Installation:** `UV_CACHE_DIR=/tmp/microduck-uv-cache uv sync --locked` completed successfully. The first sandboxed attempt failed because Git could not resolve `github.com` while fetching the pinned BAM dependency; retry with network access succeeded. uv resolved 154 packages, prepared 126, and installed 126. BAM was built from pinned commit `7aa9bb8c2d6d926fb60972e3de121893a3d7d6ec`.
- **Import/version check:** successfully imported Python, NumPy, MuJoCo, ONNX Runtime, PyTorch, `bam.model`, `bam.mujoco`, and `mjlab_microduck.bam_servos`. Versions: Python 3.12.14; NumPy 2.4.1; MuJoCo 3.10.0; ONNX Runtime 1.24.4; PyTorch 2.9.1; better-actuator-models 1.0.1. Third-party BAM modules resolved inside `.venv`; `bam_servos` resolved from `src/mjlab_microduck`.
- **Runtime compatibility:** ONNX Runtime providers listed CoreML, Azure, and CPU. `torch.version.cuda` was `None`, expected for this macOS environment. No training or CUDA operation was attempted.
- **Lock/manifest integrity:** `uv sync --locked --check` checked 126 packages and reported “Would make no changes.” `git diff --exit-code -- pyproject.toml uv.lock` passed; neither dependency file changed.
- **Interpretation:** the repository's full locked environment is installed and import-verified on Apple Silicon. This verifies dependencies and module imports, not MuJoCo model loading, viewer launch, ONNX policy execution, or simulator performance.
- **Next action:** commit and push the updated status and notebook on `research/phase-1`; after that, proceed to model inspection/viewer verification.

### 2026-12-30 — Initial static walking-model inspection scaffold

- **Current phase/milestone:** Phase 1.1 — initial MuJoCo model inspection.
- **Branch/environment:** `research/phase-1`; existing `.venv`, Python 3.12.14; locked sync check reports no changes.
- **Scene identification:** `microduck_constants.MICRODUCK_WALK_XML` identifies `robot_walk.xml` as the walking robot model. The matching generated scene is `scene_walk.xml`, whose include references `robot_walk.xml`; the robot XML declares `meshdir="assets"`, resolved relative to the XML location. No model or asset files were changed.
- **Important scope note:** `sim/body_server.py` says its runtime default is `scene.xml`, not `scene_walk.xml`, because walking-model actuator collision defaults can let the robot pass through the floor. This script is for static model/state-layout inspection only and does not step physics.
- **Artifact:** created `research/experiments/01_inspect_model.py` with MuJoCo import, absolute-path scene loading derived from the script location, `MjData` construction, and `mj_forward`. Six TODOs cover `model.nq`, `model.nv`, `model.nu`, `data.qpos`, `data.qvel`, and `data.ctrl`; each remains unanswered.
- **Verification:** `UV_CACHE_DIR=/tmp/microduck-uv-cache uv run --no-sync python research/experiments/01_inspect_model.py` succeeded and printed that the walking scene loaded and `MjData` plus forward kinematics were initialized.
- **Limitations:** successful XML loading does not establish viewer behavior, floor contact, physical simulation fidelity, or the meanings/dimensions of the requested vectors; those are the researcher's TODOs.
- **Expenditure:** no additional spend; cumulative project expenditure remains £0.
- **Next action:** researcher runs the script from the repository root, completes the six TODOs, and brings the observed values and interpretation for discussion.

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

### 2026-12-30 — Lavender livery and completed initial model/gravity inspection

- **Phase/milestone:** Phase 1.1 — model inspection evidence recorded; cosmetic livery work completed as a separate authorised task.
- **Branch/state:** worked on `research/phase-1`; prior `AGENTS.md`, `SUPERVISION.md`, `STATUS.md`, `LAB_NOTEBOOK.md`, and `research/experiments/` changes were preserved. No upstream MJCF, assets, training config, dependency manifest, or lockfile was edited.
- **Official sources checked directly:** Pollen product listing (Lavender variant), Pollen press kit, current official HF simulator, current `app/src/game/variants.js`, and historical simulator commit `2276340406d86e7d6aa51d44162ca75190377ef5`. Current `variants.js` labels `purple` as Lavender, uses the pale-blue `PALE_BLUE` eye-ring target, and defines the other component slots. Historical `#6A52C8` belongs to an older simulator eye-ring palette and is not used.
- **Colour evidence:** press kit calls its shell swatches calibrated from press photos and gives Lavender `#BFA9CF`. It only specifies yellow trim/beak qualitatively. Current simulator numeric component colours are renderer-specific targets (linear RGB and ACES scene calibration), not manufacturer production specifications. Final provenance and unresolved limitations are in `research/visualisation/COLOUR_REFERENCE.md`.
- **Implementation:** `research/visualisation/livery.py` applies runtime-only named `MjModel.mat_rgba` overrides for Lavender and restores a per-model snapshot with `apply_livery(model, "original")`. It resolves material ids by name and does not edit MJCF or mesh assets. `preview_livery.py` loads `scene_walk.xml`, selects STAND plus a modestly open beak, sets an oblique camera, supports `L` to toggle original/Lavender, and can save a screenshot.
- **Visual result:** `research/visualisation/lavender_preview.png` (640×480) was captured locally and compared side-by-side visually with Pollen's official Lavender standing product render. The palette placement is consistent for lavender outer shells, yellow trim/shoes, pale-blue eye ring, soft-purple mouth lining and soles, warm-gray face plate, and dark/gray mechanics. Exact photometric matching is not claimed because MuJoCo lighting/rendering and mesh geometry differ from the studio product render.
- **Integrity evidence:** on the 15-actuator scene, livery application left checked body masses/inertias/CoM transforms, joint definitions/ranges, DOF dynamics, geom collision/contact geometry and parameters, actuator mappings/limits/gains, sensor layout, gravity, and timestep unchanged. `apply_livery(..., "original")` restored the complete material RGBA array bit-for-bit. Model files themselves were not changed.
- **Viewer verification:** `uv run mjpython research/visualisation/preview_livery.py` launched and printed its Lavender/toggle prompt; it was closed after confirming startup. Screenshot-only command succeeded: `uv run mjpython research/visualisation/preview_livery.py --screenshot research/visualisation/lavender_preview.png --screenshot-only`.
- **Model/gravity evidence:** the researcher-edited `research/experiments/01_inspect_model.py` was run. It loaded `scene_walk.xml` and reported `nq=22`, `nv=21`, `nu=15`, initial floating-base Z `0.12 m`, gravity `[0, 0, -9.81] m/s²`, timestep `0.002 s` = 500 Hz. With zero controls, after one physics step Z velocity was `-0.01962 m/s` and Z position `0.11996076 m`; controls remained zero. This is a single-step gravity observation, not a stand/fall simulation.
- **Conceptual checkpoint:** researcher explicitly reported passing a checkpoint covering PD control, floating-base dynamics, underactuation, domain randomisation, and control decimation. It was not independently re-assessed in this cosmetic task.
- **Expenditure:** additional project spend £0.00; cumulative recorded additional spend remains £0.00. Official reference review and imagery download used public resources; AI usage remained within existing included entitlement.
- **Unresolved:** non-shell colours are simulator-derived; actual production colour specifications for accents/hardware were not found. Studio-to-MuJoCo photometric differences remain. No single-joint PD experiment was started.
- **Next:** review the artifacts, then commit and push relevant research updates. Keep this cosmetic task closed and leave the PD experiment for its separate supervised session.

### 2026-12-30 — Black camera lens preview correction

- **Question / observation:** researcher noted that the lens center looked gray and should remain black.
- **Source inspection:** `robot_walk.xml` assigns the pale-blue `eye_material` to `eye.stl`, which is an annular ring. The gray `face_part.stl` is visible through its center. `flash_lens.stl` is a distinct, small side component; darkening it alone cannot make the central camera lens black. The official Lavender product render shows a black camera lens inside the pale-blue ring.
- **Implementation:** added `add_camera_lens_overlay(spec)` in `research/visualisation/livery.py`. It derives the overlay pose from the named eye mesh transform and adds a small ellipsoid to the preview `MjSpec` with the existing dark `flash_lens_material`. It has zero mass and collision masks of zero. The L toggle hides this preview-only cap in the original-appearance view. The upstream MJCF, mesh assets, and material definitions remain unchanged.
- **Verification:** `.venv/bin/mjpython research/visualisation/preview_livery.py --screenshot research/visualisation/lavender_preview.png --screenshot-only` completed and regenerated the 640×480 local preview. The preview visibly has a black lens center and a pale-blue surrounding ring. The plain `.venv/bin/python` renderer attempt could not create a macOS CoreGraphics context; using MuJoCo's `mjpython` resolved that environment-specific renderer requirement.
- **Physical integrity:** the augmented preview model was compared with the unmodified compiled scene. The original geom arrays (after excluding only the added cap), body mass/inertia/COM, joint and DOF data, actuator and sensor data, gravity, timestep, and solver options remained identical; the new cap has no collision masks. Livery material restoration remains unchanged.
- **Interpretation / limitation:** this fixes the component color placement. The cap is a simple dark ellipsoid and does not reproduce the production lens's detailed glass reflections or concentric optical elements. No claim of exact lens material or photometric matching is made.
- **Expenditure:** £0 additional spend; cumulative additional project expenditure remains £0.
- **Next action:** review the updated close-up, then commit and push the research updates so the supervisor can access the corrected preview and provenance through GitHub.

### 2026-12-30 — Offscreen lens visibility verification

- **Observation:** when the committed preview PNG was reopened for confirmation, the lens center appeared gray. The interactive viewer had enabled the overlay's geom group, but MuJoCo's offscreen renderer had left group 5 hidden by default.
- **Correction:** `preview_livery.py` now explicitly enables `CAMERA_LENS_OVERLAY_GROUP` in the `MjvOption` passed to `Renderer.update_scene`, matching the interactive viewer configuration.
- **Verification:** reran `.venv/bin/mjpython research/visualisation/preview_livery.py --screenshot research/visualisation/lavender_preview.png --screenshot-only`; it completed the physical-integrity check and saved the updated 640×480 PNG. An enlarged crop of the eye now visibly shows the black cap inside the pale-blue ring.
- **Expenditure:** £0 additional spend; cumulative additional project expenditure remains £0.
- **Next action:** commit and push the screenshot visibility correction and documentation update.

### 2026-12-30 — Clearer camera lens preview

- **Researcher feedback:** the first screenshot and enlarged crop did not make the black lens center clear enough.
- **Adjustment:** increased the runtime ellipsoid radius from 6.5 mm to 7.9 mm. The measured eye-ring opening has an 8.65 mm minimum radius, leaving a narrow visible border while covering more of the gray face plate. The simulator-derived dark material color was retained.
- **Close-up artifact:** added `--lens-closeup PATH` to render a 1280×960 image centered on the overlay. The screenshot path temporarily raises MuJoCo's offscreen framebuffer dimensions and restores them afterward; the interactive viewer model and physics settings remain unchanged.
- **Verification:** the first 1280×960 attempt hit the scene's 640×480 framebuffer limit. After adding temporary render-only framebuffer sizing, `.venv/bin/mjpython research/visualisation/preview_livery.py --screenshot research/visualisation/lavender_preview.png --lens-closeup research/visualisation/lavender_lens_closeup.png --screenshot-only` completed. Visual inspection confirms the central lens is clearly black inside the pale-blue ring. Physical-integrity checks passed.
- **Expenditure:** £0 additional spend; cumulative additional project expenditure remains £0.
- **Next action:** commit and push the clearer close-up, updated preview, implementation, and notebook/status evidence.
