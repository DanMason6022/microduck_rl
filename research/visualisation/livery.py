"""Runtime-only visual colourways for Microduck MuJoCo models.

Only named material RGBA values are changed. This module does not edit MJCF
files, meshes, contacts, inertias, joints, actuators, or simulator options.
``add_camera_lens_overlay`` adds a separate non-colliding visual cap to an
``MjSpec`` when a scene's eye mesh contains only the surrounding ring.
"""

from __future__ import annotations

from weakref import WeakKeyDictionary

import mujoco
import numpy as np


# Colors are sRGB HEX targets. Lavender shell color is the manufacturer's
# calibrated press-kit swatch; other component targets follow the current
# official simulator's purple/Lavender variant and remain simulator-derived.
LAVENDER_MATERIAL_HEX: dict[str, str] = {
    # Printed shells.
    "trunk_base_material": "#BFA9CF",
    "left_shell_material": "#BFA9CF",
    "right_shell_material": "#BFA9CF",
    "upper_leg_left_material": "#BFA9CF",
    "upper_leg_right_material": "#BFA9CF",
    "top_head_shell_material": "#BFA9CF",
    # Face, eye ring, trim, beak, mouth lining, and shoes.
    "face_part_material": "#9B9892",
    "eye_material": "#B6CFDD",
    "bottom_head_shell_material": "#FFD23F",
    "jaw_material": "#FFD23F",
    "ankle_left_material": "#FFD23F",
    "ankle_right_material": "#FFD23F",
    "foot_left_material": "#FFD23F",
    "foot_right_material": "#FFD23F",
    "soft_mouth_top_material": "#A489B5",
    "jaw_soft_material": "#A489B5",
    "sole_left__insert_molding_material": "#8068B0",
    "sole_right__insert_molding_material": "#8068B0",
    # Exposed mechanics, adapted from the simulator's mechDark/mechGray slots.
    "np_f550_f570_3200mah_material": "#1D1D1F",
    "xl330_pg_material": "#1D1D1F",
    "xl330_mg_material": "#1D1D1F",
    "yaw2roll_material": "#1D1D1F",
    "flash_lens_material": "#191C27",
    "22x16x4_bearing__configuration__22x16x4_sealed_material": "#8B8B90",
    "shaft_sleeve_material": "#8B8B90",
    "power_support_material": "#8B8B90",
    "hip_l_material": "#8B8B90",
    "upper_leg_rigidity_plate_left_material": "#8B8B90",
    "upper_leg_rigidity_plate_right_material": "#8B8B90",
    "leg_left_material": "#8B8B90",
    "leg_right_material": "#8B8B90",
    "bearing_f6700_material": "#8B8B90",
    "cable_guide_material": "#8B8B90",
    "neck_material": "#8B8B90",
    "neck_pitch_material": "#8B8B90",
    "yaw_roll_motion_material": "#8B8B90",
    "yaw_bearing_surface_material": "#8B8B90",
    "prt0001_material": "#8B8B90",
}

_ORIGINAL_RGBA: WeakKeyDictionary[mujoco.MjModel, dict[str, np.ndarray]] = (
    WeakKeyDictionary()
)

CAMERA_LENS_OVERLAY_NAME = "research_camera_lens_overlay"
CAMERA_LENS_OVERLAY_GROUP = 5


def add_camera_lens_overlay(spec: mujoco.MjSpec) -> None:
    """Add a black, visual-only lens cap to the compiled scene specification.

    The exported ``eye`` mesh is an annulus and the center otherwise exposes
    the gray face plate. The cap is placed from the compiled mesh transform so
    it follows the named eye geom without relying on a hard-coded world pose.
    The added ellipsoid has no collision and no mass.
    """
    name = CAMERA_LENS_OVERLAY_NAME
    if spec.geom(name) is not None:
        return

    head = spec.body("bottom_head_shell")
    if head is None:
        raise ValueError("Scene is missing the bottom_head_shell body")
    eye_geom = next((geom for geom in head.geoms if geom.meshname == "eye"), None)
    if eye_geom is None:
        raise ValueError("Scene is missing the eye mesh on bottom_head_shell")

    reference = spec.compile()
    mesh_id = mujoco.mj_name2id(reference, mujoco.mjtObj.mjOBJ_MESH, "eye")
    if mesh_id < 0:
        raise ValueError("Scene is missing the compiled eye mesh")

    geom_rotation = np.empty(9, dtype=np.float64)
    mesh_rotation = np.empty(9, dtype=np.float64)
    mujoco.mju_quat2Mat(geom_rotation, eye_geom.quat)
    mujoco.mju_quat2Mat(mesh_rotation, reference.mesh_quat[mesh_id])
    geom_rotation = geom_rotation.reshape(3, 3)
    mesh_rotation = mesh_rotation.reshape(3, 3)

    # The annulus opening has an 8.65 mm minimum radius. Fill most of it while
    # leaving a narrow border, just forward of the ring's visible inner surface.
    mesh_offset = reference.mesh_pos[mesh_id] + mesh_rotation @ np.array(
        [-0.0038, 0.0, 0.0]
    )
    cap_pos = np.asarray(eye_geom.pos, dtype=np.float64) + geom_rotation @ mesh_offset
    cap_quat = np.empty(4, dtype=np.float64)
    mujoco.mju_mulQuat(cap_quat, eye_geom.quat, reference.mesh_quat[mesh_id])

    head.add_geom(
        name=name,
        type=mujoco.mjtGeom.mjGEOM_ELLIPSOID,
        pos=cap_pos,
        quat=cap_quat,
        size=(0.00045, 0.0079, 0.0079),
        material="flash_lens_material",
        contype=0,
        conaffinity=0,
        mass=0.0,
        density=0.0,
        group=CAMERA_LENS_OVERLAY_GROUP,
    )


def _hex_to_rgba(value: str) -> tuple[float, float, float, float]:
    value = value.removeprefix("#")
    if len(value) != 6:
        raise ValueError(f"Expected six-digit RGB HEX, got {value!r}")
    channels = tuple(int(value[i : i + 2], 16) / 255.0 for i in (0, 2, 4))
    return channels + (1.0,)


def _material_ids(model: mujoco.MjModel) -> dict[str, int]:
    ids = {
        name: int(
            mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_MATERIAL, name)
        )
        for name in LAVENDER_MATERIAL_HEX
    }
    missing = [name for name, material_id in ids.items() if material_id < 0]
    if missing:
        raise ValueError(
            "This model is missing materials required by the Lavender livery: "
            + ", ".join(missing)
        )
    return ids


def apply_livery(model: mujoco.MjModel, variant: str = "lavender") -> None:
    """Apply ``lavender`` or restore the model's original material colors.

    The first call snapshots original RGBA values for this model instance.
    Material names are resolved at runtime; no compiled material indices are
    hard-coded. Shared uses of one material receive the same color, while
    distinct named component materials remain independent.
    """
    if variant not in {"lavender", "original"}:
        raise ValueError("variant must be 'lavender' or 'original'")

    ids = _material_ids(model)
    if model not in _ORIGINAL_RGBA:
        _ORIGINAL_RGBA[model] = {
            name: model.mat_rgba[material_id].copy()
            for name, material_id in ids.items()
        }

    if variant == "original":
        colors = _ORIGINAL_RGBA[model]
    else:
        colors = {
            name: np.asarray(_hex_to_rgba(hex_color), dtype=np.float32)
            for name, hex_color in LAVENDER_MATERIAL_HEX.items()
        }

    for name, material_id in ids.items():
        model.mat_rgba[material_id] = colors[name]
