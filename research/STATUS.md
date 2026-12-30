# Microduck research status

**Last updated:** 2026-12-30  
**Current phase:** Phase 1 — Environment and baseline pipeline  
**Active milestone:** 1.1 — Local development and model inspection

## Latest verified progress

- Fresh clone confirmed by researcher. Fork `develop` is restored to `5cb94acc14fdaeca0e0e2b20e076b18761db0aaf`, verified equal to live official upstream `develop` after correction.
- Research documentation is preserved on `research/phase-1` at `3c63962` plus this status/notebook update. The branch is pushed and tracks `origin/research/phase-1`.
- `main` remains at `2a33a615e7839d2da18d61e737b00cb72c0cc44d`; `phase-1c-changing-training-weights` remains at `740ab3da317fbed126297bee530d679137fcf272`.
- Apple Silicon (`arm64`); Git 2.51.0, uv 0.12.9, Homebrew 6.0.21.
- Project `.venv` created with Python 3.12.14 and verified using `uv run --no-sync python --version`.
- `uv sync --dry-run --locked` resolved 154 packages; 126 would be downloaded/installed. No dependencies have been installed.
- README documents CPU policy rehearsal through `scripts/infer_policy.py`; macOS viewer launch uses `uv run mjpython ...`. The default inference path includes BAM actuator modeling.

## Environment and dependency configuration

- `pyproject.toml` requires Python `>=3.12,<3.13`; `uv.lock` targets Python 3.12.
- The locked project environment includes PyTorch 2.9.1, mjlab 1.3.0, warp-lang 1.12.0, MuJoCo 3.10.0, MuJoCo Warp 3.8.1, ONNX Runtime 1.24.4 and BAM, among other packages.
- No separate minimal macOS dependency set is documented or verified. Full locked sync is the reproducible documented route for BAM-faithful CPU rehearsal; its 126-package install awaits review.

## Conceptual assessment

- Introductory feedback and PD reasoning is documented in `LAB_NOTEBOOK.md`: the researcher distinguished position error from angular velocity, explained why derivative damping opposes motion, and calculated approximately +1.4 Nm for the stated idealized example.
- This is evidence for introductory understanding only; no practical controller experiment has been completed. No broader RL or PyTorch assessment is marked complete.

## Active work and source files

- No active simulation or training experiment. Training has not started.
- Current setup investigation: `README.md`, `scripts/infer_policy.py`, `src/mjlab_microduck/bam_servos.py`, `pyproject.toml`, and `uv.lock`.
- Detailed chronological evidence: `research/LAB_NOTEBOOK.md`.

## Outstanding issues and blockers

- Decide whether to install the full locked project environment or investigate a smaller isolated CPU inspection/inference environment.
- Identify the pinned walking model/assets and verify a viewer launch after dependencies are available.
- No model inspection script or PD time-series experiment has been completed.

## Supervisor review decisions

- Review the 126-package full-sync tradeoff versus a minimal CPU-only environment before dependency installation.

## Git branch arrangement

- `develop` is the clean upstream mirror. Research changes belong on `research/phase-1`.
- The earlier notebook entry omitted one `c` in the baseline SHA; the verified correct SHA is `5cb94acc14fdaeca0e0e2b20e076b18761db0aaf`.
- The research commit was preserved before `develop` moved. Remote `develop` was updated with an exact-value `--force-with-lease`; remote refs were checked afterward.

## Next recommended action

Commit and push this status/notebook correction on `research/phase-1`. Then agree on the dependency scope, perform the chosen install, and verify a CPU MuJoCo model/viewer path before proceeding to model inspection.
