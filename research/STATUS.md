# Microduck research status

**Last updated:** 2026-12-30  
**Current phase:** Phase 1 — Environment and baseline pipeline  
**Active milestone:** 1.1 — Local development and model inspection

**Authorized additional expenditure:** £0
**Cumulative additional expenditure recorded:** £0

## Latest verified progress

- Fresh clone confirmed by researcher. Fork `develop` is restored to `5cb94acc14fdaeca0e0e2b20e076b18761db0aaf`, verified equal to live official upstream `develop` after correction.
- Research documentation is preserved on `research/phase-1` at `3c63962` plus this status/notebook update. The branch is pushed and tracks `origin/research/phase-1`.
- `main` remains at `2a33a615e7839d2da18d61e737b00cb72c0cc44d`; `phase-1c-changing-training-weights` remains at `740ab3da317fbed126297bee530d679137fcf272`.
- Apple Silicon (`arm64`); Git 2.51.0, uv 0.12.9, Homebrew 6.0.21.
- Project `.venv` created with Python 3.12.14 and verified using `uv run --no-sync python --version`.
- `uv sync --locked` completed successfully: resolved 154 packages, prepared and installed 126, including BAM at pinned Git revision `7aa9bb8c2d6d926fb60972e3de121893a3d7d6ec`.
- Verified imports and versions: Python 3.12.14, NumPy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4, PyTorch 2.9.1, `better-actuator-models` 1.0.1, `bam.model`, `bam.mujoco`, and project `bam_servos`.
- ONNX Runtime reports `CoreMLExecutionProvider`, `AzureExecutionProvider`, and `CPUExecutionProvider`; PyTorch reports `torch.version.cuda is None`. No CUDA training was attempted.
- `uv sync --locked --check` checked 126 packages and reported “Would make no changes.” `pyproject.toml` and `uv.lock` remain unchanged.
- Static walking model and one-step gravity inspection completed in `research/experiments/01_inspect_model.py`: `nq=22`, `nv=21`, `nu=15`; initial base Z `0.12 m`; gravity `[0, 0, -9.81] m/s²`; timestep `0.002 s` (500 Hz); after one no-control step, Z velocity `-0.01962 m/s` and Z position `0.11996076 m`; controls remained zero. The researcher supplied and ran this inspection script.
- The selected scene is `src/mjlab_microduck/robot/microduck/scene_walk.xml`, which includes `robot_walk.xml` and uses the robot XML's relative `assets/` mesh directory. This is a static inspection path; `body_server.py` explicitly uses `scene.xml` for physical floor-contact simulation because the walking model's collision defaults can let it pass through the floor.
- Added `research/visualisation/livery.py`, `preview_livery.py`, `COLOUR_REFERENCE.md`, and `lavender_preview.png`. The helper changes named runtime material RGBA values and supports restoring original appearance; it does not edit MJCF or meshes.
- The current official press-kit shell swatch `#BFA9CF` is used for outer shells. Current official simulator Lavender slots guide yellow trim/shoes, pale-blue eye ring, soft-purple mouth lining and soles, warm-gray face plate, and gray/dark hardware. The historical `#6A52C8` ring is not used because current `variants.js` assigns Lavender the pale-blue ring.
- The preview was compared visually with Pollen's official Lavender standing product render. Component placement matches the visible palette; exact photometric matching is not claimed because renderers, lighting, and production/simulation geometry differ.
- `preview_livery.py` was launched with `mjpython`; screenshot-only capture succeeded. Programmatic checks confirmed 15 actuators, unchanged checked mass/inertia, joints, collision/contact, actuator, sensor, gravity and timestep fields, and exact restoration of original material RGBA.
- Follow-up lens review confirmed the main camera center appeared gray because upstream `eye.stl` is only an annular ring and exposes the gray face plate; `flash_lens.stl` is a separate side component. Added a black, non-colliding runtime ellipsoid to the preview scene using the existing dark lens material and enlarged it to fill most of the ring opening. Both viewer and screenshot rendering enable its display group; the original-view toggle hides the preview-only cap. The 1280×960 `research/visualisation/lavender_lens_closeup.png` now shows the black center clearly. Checks against the unmodified scene confirmed the added geom changes no mass, collision, joint, actuator, sensor, gravity, timestep, or solver data.
- README documents CPU policy rehearsal through `scripts/infer_policy.py`; macOS viewer launch uses `uv run mjpython ...`. The default inference path includes BAM actuator modeling.

## Environment and dependency configuration

- `pyproject.toml` requires Python `>=3.12,<3.13`; `uv.lock` targets Python 3.12.
- The installed locked project environment includes PyTorch 2.9.1, mjlab 1.3.0, warp-lang 1.12.0, MuJoCo 3.10.0, MuJoCo Warp 3.8.1, ONNX Runtime 1.24.4 and BAM 1.0.1, among other packages.
- The full locked environment is synchronized and the required imports succeeded; no minimal dependency set is being pursued.

## Conceptual assessment

- Introductory feedback and PD reasoning is documented in `LAB_NOTEBOOK.md`: the researcher distinguished position error from angular velocity, explained why derivative damping opposes motion, and calculated approximately +1.4 Nm for the stated idealized example.
- Researcher reports passing a later conceptual checkpoint covering PD control, floating-base dynamics, underactuation, domain randomisation, and control decimation. This cosmetic implementation session did not independently reassess that checkpoint; its recorded claim is attributed to the researcher.
- This is evidence for introductory understanding only; no practical controller experiment has been completed. No broader RL or PyTorch assessment is marked complete.

## Active work and source files

- No training experiment is active; training has not started. The static gravity step and cosmetic preview were completed locally.
- Cosmetic artifacts: `research/visualisation/livery.py`, `research/visualisation/preview_livery.py`, `research/visualisation/COLOUR_REFERENCE.md`, `research/visualisation/lavender_preview.png`, and `research/visualisation/lavender_lens_closeup.png`.
- Current source references: `src/mjlab_microduck/robot/microduck/robot_walk.xml`, `scene_walk.xml`, and `src/mjlab_microduck/sim/body_server.py`.
- Detailed chronological evidence: `research/LAB_NOTEBOOK.md`.

## Outstanding issues and blockers

- Non-shell component HEX values are simulator-derived because no manufacturer numeric production specification was found for those parts.
- The camera lens is represented by a simple dark runtime cap rather than the production lens's detailed reflective/concentric surface; its color placement is corrected, but surface detail is not modeled.
- Simulation mesh geometry and MuJoCo lighting differ from the official product render; exact photometric fidelity is unresolved.
- No single-joint PD experiment has been started, per instruction.

## Supervisor review decisions

- No dependency decision is pending; supervisor selected the full locked environment.

## Git branch arrangement

- `develop` is the clean upstream mirror. Research changes belong on `research/phase-1`.
- The earlier notebook entry omitted one `c` in the baseline SHA; the verified correct SHA is `5cb94acc14fdaeca0e0e2b20e076b18761db0aaf`.
- The research commit was preserved before `develop` moved. Remote `develop` was updated with an exact-value `--force-with-lease`; remote refs were checked afterward.

## Next recommended action

Review the captured Lavender preview and colour provenance, then commit and push the research changes. Keep the PD experiment for its separate supervised session.

## Expenditure status

- Cumulative additional project expenditure recorded: **£0**.
- Current additional authorized budget: **£0**. No paid services or metered operations are authorized.
