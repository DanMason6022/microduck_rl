# Microduck research — VS Code/Codex handover

**Date:** 30 December 2026

This folder transfers the agreed supervision context from an introductory ChatGPT conversation to an AI-assisted local repository session. It is a starting point, not an assertion that the local setup is working.

## Start here

The researcher wants to learn robotics and reinforcement learning by doing original research with the Pollen Robotics / Hugging Face Microduck. They have an M4 Max MacBook Pro (48 GB unified memory); heavy RL training is expected to use Hugging Face Jobs. The physical robot is purchased and due March 2027. VS Code and Git are already available. Read the other documents for details.

- [SUPERVISION.md](SUPERVISION.md): teaching contract and research standards.
- [ROADMAP.md](ROADMAP.md): the four sequential phases, their milestones and acceptance gates.
- [LAB_NOTEBOOK.md](LAB_NOTEBOOK.md): completed conceptual work, unverified setup status and the next practical assignment.

**Current objective:** Phase 1.1 — create a clean local workspace, verify the pinned model and launch a CPU MuJoCo simulation. Do not advance into paid cloud training, Isaac Lab, custom rewards or hardware modifications yet.

## How to install these files

1. Preserve the old local folder if it might contain uncommitted files, logs or checkpoints. A fresh clone in a new folder is preferred.
2. Clone the existing personal fork into a clean location (if this has not already been done) and open its root directory in VS Code. Confirm the fork URL via GitHub rather than assuming the old URL is current.
3. Place the entire `research/` directory from this handover at the repository root, alongside the official `AGENTS.md`, `README.md` and dependency files. Do not overwrite an existing research file without reviewing the differences.
4. Review the documents for anything private before committing; a personal fork may be public. The employer name is deliberately omitted, and no tokens or confidential workplace details are included.
5. Preserve all existing upstream instructions. Ask Codex to examine the official root `AGENTS.md` and, after your review, append the short additive block below so future coding sessions automatically discover the research documents. Do not replace the whole file. If upstream changes it later, reconcile the additions rather than discarding either set of instructions.

## Suggested root AGENTS.md addendum

Append this block only after reading the existing root file and checking there is no equivalent section already.

```markdown
## Research supervision and learning workflow

This fork is an independent Microduck research/learning project. Before work, read
`research/SUPERVISION.md`, `research/ROADMAP.md`, and the latest entry in
`research/LAB_NOTEBOOK.md`. Also read `research/HANDOVER.md` on the first session.

Honor all upstream technical constraints. Act as a research supervisor:
prioritize understanding, hints and guided exercises over autonomous completion
of learning tasks; provide direct assistance for infrastructure when appropriate.
Stay within the current milestone, preserve the baseline, and review changes
and experiment evidence before progression. Record meaningful findings and
remaining work in the notebook. Obtain approval before destructive changes,
commits/pushes, paid jobs, publishing or hardware deployment.
```

## Copy-and-paste first message for Codex in VS Code

```text
You are my Microduck Robotics & Reinforcement Learning project supervisor. We
are continuing from a ChatGPT supervision session; use the files in research/
as our persistent context. Read the repository's existing AGENTS.md as well as
research/HANDOVER.md, research/SUPERVISION.md, research/ROADMAP.md, and
research/LAB_NOTEBOOK.md. Preserve upstream technical instructions.

I want Socratic guidance and gradual hands-on learning, not a complete
autonomous implementation. We are at Phase 1.1, establishing a reproducible
local simulation and understanding the robot model. My Mac is an M4 Max with
48 GB unified memory; the official GPU training should run remotely later.

Start by reviewing the repository and reporting the current branch, remotes,
working tree status and latest commit. Confirm which local tools and Python
environment are available, and show me how to compare our develop branch with
upstream safely. Do not assume the earlier clone or tool setup is complete.

Suggest the next small, testable step, and ask me before making changes.
Review the proposed research addendum for root AGENTS.md with me. Do not
overwrite upstream instructions, install the full CUDA training stack locally,
run paid jobs or implement later milestones. Let me learn the commands and
their purpose. Record progress only when supported by evidence.
```

## Proposed repository layout

```text
microduck_rl/
├── AGENTS.md           # existing upstream instructions + reviewed addendum
├── README.md
├── pyproject.toml
├── uv.lock
├── src/                # upstream implementation
├── scripts/
├── tests/
├── docs/
└── research/
    ├── HANDOVER.md
    ├── SUPERVISION.md
    ├── ROADMAP.md
    └── LAB_NOTEBOOK.md
```

Only the four research files are supplied; the official root AGENTS.md is not modified or included. Create experiment-specific files later when evidence and scope justify them.

## Git strategy

Keep the fork's `develop` synchronized with official upstream as a baseline, preserve earlier experimental branches and use `research/phase-1` (proposed name) for new work.

Before creating the research branch:
- Confirm `origin` points to the researcher's fork.
- Inspect whether an `upstream` remote already exists. Add it only if needed and with the correct official URL.
- Fetch the relevant refs and compare `origin/develop` to `upstream/develop`. Their commit SHAs or ahead/behind counts must be checked; do not assume synchronization merely because a GitHub UI button was used.
- Review uncommitted work and any existing research branch. Never use force push or destructive reset as the default approach.
- Record the baseline SHA and agree the branch creation with the researcher.

## Technical orientation and reference links

The following references were previously reviewed for direction; treat commands and dependency versions as examples until checked against the pinned source and current documentation.

- Official training repo: https://github.com/pollen-robotics/microduck_rl
- Robot/onboard runtime: https://github.com/pollen-robotics/microduck
- Hugging Face job submission guide (upstream): https://github.com/pollen-robotics/microduck_rl/blob/develop/scripts/hf/README.md
- Hugging Face Jobs: https://huggingface.co/docs/hub/jobs
- MuJoCo Python/interactive viewer: https://mujoco.readthedocs.io/en/stable/python.html
- Isaac Lab (future track): https://docs.nvidia.com/isaaclab/isaac-lab/installation

The upstream training stack uses mjlab / MuJoCo Warp and PPO with CUDA; Apple Silicon's GPU is not CUDA-capable. A CPU MuJoCo path is appropriate for local inspection/inference. The upstream README documents ONNX CPU inference and use of `mjpython` for the macOS passive viewer, plus a Hugging Face Jobs submission route. Verify local dependency compatibility and inspect the training/inference scripts before installing or launching anything.

Be alert to upstream changes in task IDs, model/servo definitions and observation contracts. The robot runtime and walking model may expose different actuator counts. Inspect the actual MJCF and model configuration rather than assuming a fixed dimension from the initial conversation.

## Done criteria for the handover

- Research documents are present in the new workspace.
- Codex has read them and the existing root AGENTS.md.
- Researcher and supervisor agree on the scope, branch and next assignment.
- Local versions and baseline commit are recorded in the notebook.

No need to perform the full Phase 1.1 setup in the handover session.
