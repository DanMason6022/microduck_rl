# Microduck Lavender colour reference

## Evidence hierarchy and rendering notes

The press kit states that its shell swatches are calibrated from the product
press photos and lists Lavender as `#BFA9CF`. This is the only component HEX
found in manufacturer-published material. The press kit describes Lavender as
having yellow trim and beak, but does not publish exact production HEX values
for those accents.

The current official simulator `variants.js` labels its internal `purple`
variant as **Lavender**. It defines component slots and simulator target colours
for the pale-blue eye ring, yellow trim/beak/shoe uppers, soft-purple mouth,
purple soles, face plate, and mechanical hardware. Its comments say those RGB
triples are linear-space and adjusted for the Three.js ACES tone-mapped scene;
they are not production paint/material specifications. The file also says its
Lavender shell material predates the press-kit recalibration. Therefore this
implementation uses press-kit `#BFA9CF` for all outer shells and uses simulator
targets only for other colours where no production RGB is published.

The exact local MJCF material names below were inspected in
`src/mjlab_microduck/robot/microduck/robot_walk.xml`. `livery.py` resolves them
by name at runtime. The values are converted from sRGB HEX bytes to normalized
RGBA as `(R/255, G/255, B/255, 1)` for `MjModel.mat_rgba`; no indices are
hard-coded. Materials shared by multiple geoms are shared only within the
listed semantic part (for example, a sole's visual and collision geoms use the
same material); distinct shell, trim, eye, and hardware materials stay separate.

## Palette

| Component | Local MJCF material(s) / visual mesh | HEX | Normalized sRGB RGBA | Source and classification | Confidence / unresolved points |
| --- | --- | --- | --- | --- | --- |
| Trunk, side, upper-leg, and head-dome shells | `trunk_base_material` / `trunk_base.stl`; `left_shell_material` / `left_shell.stl`; `right_shell_material` / `right_shell.stl`; `upper_leg_left_material` / `upper_leg_left.stl`; `upper_leg_right_material` / `upper_leg_right.stl`; `top_head_shell_material` / `top_head_shell.stl` | `#BFA9CF` | `(0.74902, 0.66275, 0.81176, 1)` | [Pollen press kit](https://pollen-robotics.com/microduck/press-kit/), “calibrated shell colours from the press photos” | High confidence in the published target; printed part, lighting, and display may still differ. |
| Face plate around eye | `face_part_material` / `face_part.stl` | `#9B9892` | `(0.60784, 0.59608, 0.57255, 1)` | [Current official simulator `variants.js`](https://huggingface.co/spaces/pollen-robotics/microduck-simulator/blob/main/app/src/game/variants.js), `WARM_GRAY` | Simulator-derived only; no exact manufacturer RGB found. |
| Eye ring/detail | `eye_material` / `eye.stl` | `#B6CFDD` | `(0.71373, 0.81176, 0.86667, 1)` | Current official simulator Lavender slot `eyeRing: PALE_BLUE` | Simulator-derived; local `eye.stl` is the ring/detail mesh, while lens stays dark. Current definition supersedes the older purple-ring palette. |
| Main camera lens in preview | Runtime `research_camera_lens_overlay` ellipsoid on `bottom_head_shell`, using `flash_lens_material` | `#191C27` | `(0.09804, 0.10980, 0.15294, 1)` | Current official simulator `LENS` linear RGB `(0.01, 0.012, 0.02)` converted to sRGB; official product render supports black placement | Dark lens placement is visually supported. Exact production RGB and reflectance are unknown; the simple cap does not model the production lens optics or reflections. |
| Side flash lens | `flash_lens_material` / `flash_lens.stl` | `#191C27` | `(0.09804, 0.10980, 0.15294, 1)` | Same current official simulator `LENS` target converted to sRGB | Simulator-derived target; the local flash-lens mesh is separate from the central camera lens. Render response affects appearance. |
| Yellow head trim and rigid lower beak | `bottom_head_shell_material` / `bottom_head_shell.stl`; `jaw_material` / `jaw.stl` | `#FFD23F` | `(1, 0.82353, 0.24706, 1)` | [Press kit](https://pollen-robotics.com/microduck/press-kit/) confirms yellow trim/beak; exact HEX from current official simulator `CLEAN_YELLOW` | Medium confidence in placement, lower confidence in physical RGB because the HEX is simulator-derived. |
| Yellow foot uppers and ankle brackets | `foot_left_material`, `foot_right_material` / `foot_left.stl`, `foot_right.stl`; `ankle_left_material`, `ankle_right_material` / corresponding ankle meshes | `#FFD23F` | `(1, 0.82353, 0.24706, 1)` | Current official simulator Lavender `feet` slot (`CLEAN_YELLOW`) | Simulator-derived; production images support yellow shoes, but no manufacturer numeric spec. |
| Soft mouth lining and tongue | `soft_mouth_top_material` / `soft_mouth_top.stl`; `jaw_soft_material` / `jaw_soft.stl` | `#A489B5` | `(0.64314, 0.53725, 0.70980, 1)` | Current official simulator Lavender `beakUpper` and `tongue` slots (`SOFT_PURPLE`) | Simulator-derived; press imagery confirms the inner contrasting region but does not give HEX. |
| Foot soles | `sole_left__insert_molding_material`, `sole_right__insert_molding_material` / sole meshes | `#8068B0` | `(0.50196, 0.40784, 0.69020, 1)` | Current official simulator Lavender `soles` slot (`PURPLE_SOLE`) | Simulator-derived; production imagery supports purple soles, exact physical RGB unconfirmed. |
| Servo housings and dark hardware | `xl330_pg_material`, `xl330_mg_material`; `yaw2roll_material`; `np_f550_f570_3200mah_material` | `#1D1D1F` | `(0.11373, 0.11373, 0.12157, 1)` | Current official simulator `mechDark` target; local mesh/material-name adaptation | Simulator-derived. Hardware finish, highlights, and actual material reflectance are not represented by flat RGBA alone. |
| Gray brackets and exposed mechanics | `hip_l_material`; `upper_leg_rigidity_plate_left_material`, `upper_leg_rigidity_plate_right_material`; `leg_left_material`, `leg_right_material`; `power_support_material`; `neck_material`, `neck_pitch_material`; bearing, shaft, cable-guide, and yaw-bearing materials; `prt0001_material` | `#8B8B90` | `(0.54510, 0.54510, 0.56471, 1)` | Current official simulator `GRAY` / `mechGray` targets, adapted to local mesh names | Simulator-derived. Generic hardware groupings may not match every production finish. |

## Preserved existing accent

`th_6p_l5_8_w5_8_p2_00_ls4_5_tl_material` remains unchanged from the upstream
MJCF. It is a small yellow/orange hardware detail, and the inspected official
variant mapping provides no Lavender-specific semantic match for that local
mesh. Leaving it intact avoids assigning a guessed component role.

## Historical discrepancy and production fidelity

The user-provided preliminary `#6A52C8` eye-ring value appears in the official
simulator's historical commit
[2276340406d86e7d6aa51d44162ca75190377ef5](https://huggingface.co/spaces/pollen-robotics/microduck-simulator/commit/2276340406d86e7d6aa51d44162ca75190377ef5).
The current `main` version labels `purple` as Lavender and assigns its `eyeRing`
to `PALE_BLUE` (`#B6CFDD` target), so the historical purple ring is not used.

Visual comparison was made against Pollen's official [Lavender standing product
render](https://store.pollen-robotics.com/cdn/shop/files/microduck-lavender-standing.png)
and the current simulator mapping. The local render reproduces the visible
placement of lavender shells, yellow trim/shoes, pale-blue eye ring with a black
camera center, purple mouth lining/soles, gray face plate, and dark/gray
mechanics. In the upstream MJCF, `eye.stl` is a ring and the gray face plate is
visible through its center; the main lens cap is therefore a preview-only,
non-colliding runtime ellipsoid. It is not claimed
to be an exact photometric match: the product image uses studio lighting and
production materials; MuJoCo uses a different renderer, scene lighting, and the
published simulation meshes. The press-kit swatch is the strongest numeric
shell evidence, but image pixels can shift under those rendering conditions.
