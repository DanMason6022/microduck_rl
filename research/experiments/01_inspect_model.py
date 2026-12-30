"""Guided first look at Microduck's walking MJCF model.

Run from the repository root with:
    uv run python research/experiments/01_inspect_model.py

The TODOs are intentionally left for the researcher.

This is a static model inspection. The generated walking scene matches
robot_walk.xml, but body_server.py uses scene.xml for physical floor-contact
simulation because the walking model's collision defaults can let the robot
pass through the floor. Do not treat this scene as a validated drop-in for
dynamic floor-contact simulation.
"""

from pathlib import Path

import mujoco


REPO_ROOT = Path(__file__).resolve().parents[2]
SCENE_PATH = (
    REPO_ROOT
    / "src"
    / "mjlab_microduck"
    / "robot"
    / "microduck"
    / "scene_walk.xml"
)


def main() -> None:
    # The scene includes robot_walk.xml and its floor. MuJoCo resolves the
    # nested robot include and its `assets/` meshes relative to these XML files.
    model = mujoco.MjModel.from_xml_path(str(SCENE_PATH))
    data = mujoco.MjData(model)
    mujoco.mj_forward(model, data)

    print(f"Loaded walking scene: {SCENE_PATH.relative_to(REPO_ROOT)}")
    print("Created MjData and ran one forward-kinematics update.")

    # TODO 1: Inspect model.nq. What does nq count?
    print(f"model.nq = {model.nq}")
    pass


    # TODO 2: Inspect model.nv. Why can nv differ from nq?
    print(f"model.nv = {model.nv}")
    pass

    # TODO 3: Inspect model.nu. What does nu count?
    print(f"model.nu = {model.nu}")
    pass

    # TODO 4: Inspect data.qpos. What state does this vector store?
    print(f"data.qpos = {data.qpos}")
    pass

    # TODO 5: Inspect data.qvel. What state does this vector store?
    print(f"data.qvel = {data.qvel}")
    pass

    # TODO 6: Inspect data.ctrl. What values are expected in this vector?
    print(f"data.ctrl = {data.ctrl}")
    pass
    print("Gravity:", model.opt.gravity)
    print("Physics timestep:", model.opt.timestep)

    mujoco.mj_step(model, data)

    print("qpos after one step:", data.qpos)
    print("qvel after one step:", data.qvel)
    print("ctrl after one step:", data.ctrl)


if __name__ == "__main__":
    main()
