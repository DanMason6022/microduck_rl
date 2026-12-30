"""Show or capture the Microduck Lavender livery in the MuJoCo viewer.

Interactive macOS launch (press L to toggle original/Lavender):
    uv run mjpython research/visualisation/preview_livery.py

Headless/offscreen screenshot:
    uv run mjpython research/visualisation/preview_livery.py \\
        --screenshot research/visualisation/lavender_preview.png --screenshot-only

Lens close-up:
    uv run mjpython research/visualisation/preview_livery.py \\
        --lens-closeup research/visualisation/lavender_lens_closeup.png --screenshot-only
"""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

import mujoco
import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))

from research.visualisation.livery import (  # noqa: E402
    CAMERA_LENS_OVERLAY_GROUP,
    CAMERA_LENS_OVERLAY_NAME,
    add_camera_lens_overlay,
    apply_livery,
)


SCENE_PATH = (
    REPO_ROOT
    / "src"
    / "mjlab_microduck"
    / "robot"
    / "microduck"
    / "scene_walk.xml"
)

_PHYSICS_ARRAYS = (
    "body_mass",
    "body_inertia",
    "body_ipos",
    "body_iquat",
    "jnt_type",
    "jnt_axis",
    "jnt_pos",
    "jnt_qposadr",
    "jnt_dofadr",
    "jnt_range",
    "jnt_limited",
    "jnt_actfrclimited",
    "jnt_actfrcrange",
    "dof_armature",
    "dof_damping",
    "dof_frictionloss",
    "body_parentid",
    "body_rootid",
    "body_pos",
    "body_quat",
    "geom_type",
    "geom_size",
    "geom_pos",
    "geom_quat",
    "geom_contype",
    "geom_conaffinity",
    "geom_condim",
    "geom_friction",
    "geom_solref",
    "geom_solimp",
    "geom_solmix",
    "geom_margin",
    "geom_gap",
    "geom_priority",
    "geom_dataid",
    "actuator_trnid",
    "actuator_ctrllimited",
    "actuator_ctrlrange",
    "actuator_forcelimited",
    "actuator_forcerange",
    "actuator_actlimited",
    "actuator_actrange",
    "actuator_gear",
    "actuator_dynprm",
    "actuator_gainprm",
    "actuator_biasprm",
    "actuator_trntype",
    "actuator_dyntype",
    "actuator_gaintype",
    "actuator_biastype",
    "sensor_type",
    "sensor_datatype",
    "sensor_objtype",
    "sensor_objid",
    "sensor_dim",
    "sensor_adr",
)


def _physics_snapshot(model: mujoco.MjModel) -> dict[str, np.ndarray | float]:
    snapshot: dict[str, np.ndarray | float] = {
        name: np.asarray(getattr(model, name)).copy() for name in _PHYSICS_ARRAYS
    }
    snapshot["gravity"] = np.asarray(model.opt.gravity).copy()
    snapshot["timestep"] = float(model.opt.timestep)
    for name in (
        "integrator",
        "solver",
        "iterations",
        "ls_iterations",
        "noslip_iterations",
        "tolerance",
        "noslip_tolerance",
        "impratio",
    ):
        if hasattr(model.opt, name):
            snapshot[f"opt.{name}"] = np.asarray(getattr(model.opt, name)).copy()
    return snapshot


def _assert_physics_unchanged(
    model: mujoco.MjModel, baseline: dict[str, np.ndarray | float]
) -> None:
    for name, before in baseline.items():
        if name == "gravity":
            after = np.asarray(model.opt.gravity)
        elif name == "timestep":
            after = float(model.opt.timestep)
        elif name.startswith("opt."):
            after = np.asarray(getattr(model.opt, name.removeprefix("opt.")))
        else:
            after = np.asarray(getattr(model, name))
        if isinstance(before, np.ndarray):
            unchanged = np.array_equal(before, after)
        else:
            unchanged = before == after
        if not unchanged:
            raise RuntimeError(f"Livery unexpectedly changed physics field {name}")


def _model_and_data() -> tuple[mujoco.MjModel, mujoco.MjData]:
    upstream_model = mujoco.MjModel.from_xml_path(str(SCENE_PATH))
    spec = mujoco.MjSpec.from_file(str(SCENE_PATH))
    add_camera_lens_overlay(spec)
    model = spec.compile()
    if model.nu != 15:
        raise RuntimeError(f"Expected current 15-actuator model, got nu={model.nu}")
    _assert_overlay_is_visual_only(upstream_model, model)
    data = mujoco.MjData(model)
    stand_key = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_KEY, "STAND")
    if stand_key >= 0:
        mujoco.mj_resetDataKeyframe(model, data, stand_key)
    mouth_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_JOINT, "mouth")
    if mouth_id >= 0:
        # Show a modestly open beak so its lining and tongue are visible.
        qpos_address = int(model.jnt_qposadr[mouth_id])
        data.qpos[qpos_address] = np.deg2rad(18.0)
    mujoco.mj_forward(model, data)
    return model, data


def _assert_overlay_is_visual_only(
    upstream_model: mujoco.MjModel, preview_model: mujoco.MjModel
) -> None:
    """Check the added lens cap leaves all physical/control data unchanged."""
    cap_id = mujoco.mj_name2id(
        preview_model, mujoco.mjtObj.mjOBJ_GEOM, CAMERA_LENS_OVERLAY_NAME
    )
    if cap_id < 0 or preview_model.ngeom != upstream_model.ngeom + 1:
        raise RuntimeError("Camera lens overlay is missing or changed geom count unexpectedly")
    if (upstream_model.nq, upstream_model.nv, upstream_model.nu) != (
        preview_model.nq,
        preview_model.nv,
        preview_model.nu,
    ):
        raise RuntimeError("Camera overlay changed the model state or action sizes")

    for name, baseline in _physics_snapshot(upstream_model).items():
        if name == "gravity":
            after = np.asarray(preview_model.opt.gravity)
        elif name == "timestep":
            after = float(preview_model.opt.timestep)
        elif name.startswith("opt."):
            after = np.asarray(
                getattr(preview_model.opt, name.removeprefix("opt."))
            )
        else:
            after = np.asarray(getattr(preview_model, name))
        if name.startswith("geom_"):
            after = np.delete(after, cap_id, axis=0)
        if isinstance(baseline, np.ndarray):
            unchanged = np.array_equal(baseline, after)
        else:
            unchanged = baseline == after
        if not unchanged:
            raise RuntimeError(f"Camera overlay changed physical field {name}")

    if preview_model.geom_contype[cap_id] or preview_model.geom_conaffinity[cap_id]:
        raise RuntimeError("Camera overlay must be present and non-colliding")
    print("Camera lens overlay verified: no collision, mass, control, or dynamics changes.")


def _camera() -> mujoco.MjvCamera:
    camera = mujoco.MjvCamera()
    mujoco.mjv_defaultCamera(camera)
    camera.lookat[:] = (0.0, 0.0, 0.13)
    camera.distance = 0.62
    camera.azimuth = 135.0
    camera.elevation = -13.0
    return camera


def _lens_camera(model: mujoco.MjModel, data: mujoco.MjData) -> mujoco.MjvCamera:
    camera = _camera()
    cap_id = mujoco.mj_name2id(
        model, mujoco.mjtObj.mjOBJ_GEOM, CAMERA_LENS_OVERLAY_NAME
    )
    if cap_id < 0:
        raise RuntimeError("Camera lens overlay is missing from the preview model")
    camera.lookat[:] = data.geom_xpos[cap_id]
    camera.distance = 0.11
    return camera


def _save_screenshot(
    model: mujoco.MjModel,
    data: mujoco.MjData,
    output_path: Path,
    *,
    camera: mujoco.MjvCamera | None = None,
    height: int = 480,
    width: int = 640,
) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    scene_option = mujoco.MjvOption()
    scene_option.geomgroup[CAMERA_LENS_OVERLAY_GROUP] = 1
    visual_global = model.vis.global_
    previous_framebuffer = (visual_global.offwidth, visual_global.offheight)
    visual_global.offwidth = max(visual_global.offwidth, width)
    visual_global.offheight = max(visual_global.offheight, height)
    try:
        with mujoco.Renderer(model, height=height, width=width) as renderer:
            render_camera = camera if camera is not None else _camera()
            renderer.update_scene(
                data, camera=render_camera, scene_option=scene_option
            )
            pixels = renderer.render()
    finally:
        visual_global.offwidth, visual_global.offheight = previous_framebuffer
    from PIL import Image

    Image.fromarray(pixels).save(output_path)
    print(f"Saved Lavender preview: {output_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--screenshot",
        type=Path,
        help="save an offscreen PNG at this path before opening the viewer",
    )
    parser.add_argument(
        "--screenshot-only",
        action="store_true",
        help="save the screenshot and exit without opening the interactive viewer",
    )
    parser.add_argument(
        "--lens-closeup",
        type=Path,
        help="also save a 1280x960 close-up centered on the camera lens",
    )
    args = parser.parse_args()
    if args.screenshot_only and args.screenshot is None and args.lens_closeup is None:
        parser.error("--screenshot-only requires --screenshot or --lens-closeup")

    model, data = _model_and_data()
    physics = _physics_snapshot(model)
    apply_livery(model, "lavender")
    _assert_physics_unchanged(model, physics)

    if args.screenshot:
        _save_screenshot(model, data, args.screenshot)
    if args.lens_closeup:
        _save_screenshot(
            model,
            data,
            args.lens_closeup,
            camera=_lens_camera(model, data),
            height=960,
            width=1280,
        )
    if args.screenshot_only:
        return

    state = {"variant": "lavender"}

    def key_callback(keycode: int) -> None:
        # GLFW key code for L. Use it as a simple compare toggle without adding
        # another runtime dependency beyond the MuJoCo viewer's existing GLFW.
        if keycode != ord("L"):
            return
        state["variant"] = (
            "original" if state["variant"] == "lavender" else "lavender"
        )
        apply_livery(model, state["variant"])
        viewer.opt.geomgroup[CAMERA_LENS_OVERLAY_GROUP] = int(
            state["variant"] == "lavender"
        )
        _assert_physics_unchanged(model, physics)
        print(f"Showing {state['variant']} livery (press L to toggle).")

    print("Showing Lavender. Press L to toggle the original appearance.")
    with mujoco.viewer.launch_passive(model, data, key_callback=key_callback) as viewer:
        with viewer.lock():
            viewer.cam.lookat[:] = (0.0, 0.0, 0.13)
            viewer.cam.distance = 0.62
            viewer.cam.azimuth = 135.0
            viewer.cam.elevation = -13.0
            viewer.opt.geomgroup[CAMERA_LENS_OVERLAY_GROUP] = 1
        while viewer.is_running():
            viewer.sync()
            time.sleep(1 / 60)


if __name__ == "__main__":
    main()
