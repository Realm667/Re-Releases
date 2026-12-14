# Environmental presentation

## Current behavior

- **Rain-wet surfaces:** on Medium and High, eligible wet TNT02 floors sample a
  baked outdoor environment in the opaque material pass. A 256 × 128 upper
  hemisphere captured beside the lavafall supplies the sky, stone silhouettes
  and lava. The view vector, a finite-distance approximation and subtle moving
  ripples move the reflection across irregular wet patches. The local scene
  fades to an azimuth-averaged neutral outdoor response away from the courtyard.
  The local wet reflection strength slider covers 0–300% in 25% steps.
  100% reproduces the original 16% peak weight. The default 200% peaks at
  32%. Zero retains rain darkening and releases wet mirror planes. Both
  rendering modes follow wetness, patch coverage and viewing angle.
  Low retains darkening and drying. The environment menu's **Exact wet-floor
  reflections** option restores live walls, sky and actors on Medium and High
  where the engine permits native plane reflections. Disabling precise mirrors
  releases any previously selected planes, including those restored from saves.
  The optional mirror path ranks nearby eligible floors every seven tics and
  shares at most two heights. Other authored mirrors are independent of this option.
  The original rain exposure, partial shelter, drying, terrain and material
  relief apply to all 3,207 candidate floor/wall faces. Walls only darken.
- **Underwater:** water level 3 enables general blur and increasing distance blur.
  At 256 units the sample radius is about 3.2 output pixels, increasing to 5.85
  at 1024 units. Water/slime/blood tints remain; existing liquid distortion is
  independent. Reduced effects disables the additional treatment.
- **TNT01 pool surface:** looking across the top of either swimmable 3D floor
  adds a slight ripple and softens the scene beyond it. This uses the underwater
  atmosphere setting and respects reduced effects. The 24 by 19 visibility grid
  shares the distance blur traces when enabled. With distance blur off, it runs
  independently in TNT01. A before-bloom pass keeps HUD sprites sharp.
  The mask is approximate at thin edges and during rapid camera motion.
- **Caustics removed:** no runtime water-light branch, placement bindings, water
  material aliases or generated water shader remain. Original liquid rendering
  and underwater atmosphere remain independent.
- **Footprints:** approved alternating snow and wet sole marks are unchanged,
  including moving-floor support, budgets and lifetimes.
- **Mechanisms:** one cloud is emitted every 2–5 tics while a floor, door or
  ceiling moves. A jittered grid visits the sector area; no complete start/stop
  burst remains. Four soft shapes retain size, aspect, orientation and drift
  variation. Individual clouds fade in over six tics, then fade over 2–3 seconds.
  Their transparency is independent of mover start/stop. Both position endpoints
  follow their supporting plane; closing gaps fade clouds out over ten tics.
  Nearby motion adds a small, silent native quake: stronger decaying impulses
  at start/stop, lighter vibration while moving, falling to zero within 512 units.
  Quakes have zero damage radius and zero thrust and respect reduced effects.
- **Scenic lighting:** remains removed, as approved.
- **Local lava heat:** generated source tables cover eligible lava floors and
  visible lower/middle/upper wall pieces in all nine lava-bearing campaign maps.
  No actors need to be placed by hand. At runtime, up to six invisible cosmetic
  anchors follow nearby camera-facing sources (three at medium, one at low
  quality), with hysteresis and soft transitions. Overlapping volumes combine
  by their strongest mask, keeping displacement at the approved maximum of
  3.5 pixels per component instead of multiplying it. The final pass adds a
  restrained amber haze and a five-tap warm-pixel bloom inside the same occluded
  mask. The haze/glow is applied once, including where several sources overlap. The original laboratory
  prototype remains available separately for comparison. Switch that prototype
  off when reviewing production heat to avoid stacking the two systems.

No production map geometry is rewritten. Start a fresh map after updating;
older saved environmental objects and tables are not a migration target.

## Rendering limits

Native planar reflections are limited here to horizontal floors without existing
reflectivity, nonstandard portals, height-transfer water or 3D-floor stacks.
Vertical walls and slopes cannot use this masking path. Native mirror rendering
must be supported/enabled by the hardware renderer. This is not screen-space
reflection or a renderer modification; reflected scene rendering has a cost.

The wet shader shares the existing UENVSTATE sampler with the wetness data,
including on organic terrain and blended sky edges. The upper 256 canvas rows
hold the wet cells. Rows 256–383 contain the UWETPROB panorama and row 384
holds its neutral luminance by elevation. UWETPROB is an authored capture
from TNT02 at (3908, 3739, −138), eye height 41, in eight 45-degree yaw steps
at elevations 18° and 65°. The baked range extends 12° below the horizon.
Recapture if the courtyard geometry or lavafall moves. Rain bindings continue
to regenerate from map geometry independently.

Rain exposure uses a bounded grid, about 64 map units with a per-face cap. Roof
and rain-direction traces include solid 3D floors. Boundaries of partial overhangs
remain approximate, and newly visited large surfaces take time to settle.
Wet values interpolate smoothly; integer lattice hashing avoids noise seams.

UZDoom 5.0.1 custom postprocessing does not expose native scene depth. The camera-
aligned 8 x 4 static-geometry ray grid estimates underwater distance. It excludes
actors and cannot resolve every silhouette. Heat uses that grid over its projected
actor bounds and conservatively clips against nearby geometry. Thin occluders,
portals, stereo views and complex stacked volumes remain approximation limits. Generated control sectors are excluded; this does
not reconstruct arbitrary 3D-floor top surfaces or dynamically created geometry.
Parameters stay within a conservative 128-byte GPU budget per pass. The six
consecutive heat passes carry the maximum mask in intermediate RGBA16F alpha;
the final pass restores alpha to one. At most 192 local geometry rays run per tic.

Computed ACS movement tags and polyobjects are not guaranteed automatic mechanism
discovery. Snow marks remain visual and do not displace map geometry.

## Manual checks

Use hardware rendering, quality 3 and reduced effects off:

```text
UTNT_fxquality 3
UTNT_reducedfx false
weatherfx true
gl_plane_reflection true
UTNT_wetplanarmirrors false
UTNT_wetsurfaces true
UTNT_underwateratmosphere true
UTNT_footprints true
UTNT_mechanismfx true
netevent environmentstats
```

Load the current package plus the regenerated laboratory addon:

```powershell
& "G:/Entwicklung/DoomDev/Projects/wolfendoom.dev/#standalone/uzdoom.exe" -iwad "G:/Entwicklung/DoomDev/DOOM2.WAD" -file "G:/Entwicklung/DoomDev/Projects/realm667.git/tutnt.pk3" "G:/Entwicklung/DoomDev/Projects/realm667.git/tools/fixtures/environment" +playerclass Marine +map ENVTEST
```anvpos 32 384 0`, walk and look back |
| Water: wall 256 units away | `netevent envpos 512 2304 -192`, `netevent envview 90 0` |
| Water: wall 512 / 1024 units away | `netevent envpos 512 2048 -192` / `netevent envpos 512 1536 -192`, `netevent envview 90 0` |
| Water comparison | `UTNT_underwateratmosphere true` / `false`; hall is 1024 x 1536 units |
| Long platform motion / dust | `netevent envfly`, `netevent envpos 650 384 112`, `netevent envview 0 25`, `netevent envstream` |
| Very short motion | `netevent envshort`; raises the platform by only two units |
| Door dust | `netevent envpos 1280 384 0`, `netevent envview 90 0`, `netevent envdoor`; door opens and closes |
| Moving ceiling dust | `netevent envpos 1408 1088 0`, `netevent envview 90 -15`, `netevent envceiling`; reverse with `netevent envceilingup` |
| Production heat | `UTNT_localheatprototype false`, `UTNT_shaderoverlayswitch true`, `UTNT_heatstrength 1`, `netevent envpos 690 128 0`, `netevent envview 0 0`, `netevent localheatstats` |
| Floor heat prototype | `netevent envpos 690 128 0`, `netevent envview 0 0`, `netevent heatlabmode 0`, `UTNT_localheatprototype true` |
| Wall heat | Same position; `netevent heatlabmode 1` |
| Heat comparison | `UTNT_localheatprototype true` / `false`; watch moving wall edges behind the hot volume |
| Heat diagnostic coverage | `UTNT_heatlabmask true`; **return to actual shimmer with `UTNT_heatlabmask false`** |
| Hidden source | `netevent heatlabmode 2`, `netevent envpos 128 384 0`, `netevent envview 0 -15` |

For campaign rain: `map TNT02`, then `warp 2944 3568 -496`. Look across the
island floor, allow roughly 10 seconds for wetness and compare the wetness option.

## Generation and validation

```text
python -B tools/build_environment_fx.py
python -B tools/build_local_heat.py
python -B -m unittest discover -s tools -p test_local_heat.py
python -B tools/build_environment_fx.py --check
python -B -m unittest discover -s tools -p test_environment_contracts.py
python -B tools/test_environment_fx.py --case compile --mod tutnt.pk3
python -B tools/test_environment_fx.py --renderer 0 --mod tutnt.pk3
python -B tools/test_environment_fx.py --renderer 1 --mod tutnt.pk3
python -B tools/test_environment_fx.py --case prototype --renderer 1 --mod tutnt.pk3
python -B tools/test_environment_fx.py --case motion --renderer 0 --mod tutnt.pk3
python -B tools/test_environment_fx.py --case motion --renderer 1 --mod tutnt.pk3
```

The test harness explicitly renders while unfocused, so OpenGL captures actual
scenes instead of retaining the startup image. Runtime checks cover rain exposure,
shelter, native mirror state, real submersion, footprints, mechanisms and save/load.
Contract checks cover shader budgets, packed distances, dust alpha/pivots/variants
and removal of water-light bindings. Visual evidence and exact console sequences
are under `D:/Codex/ReReleases/UTNT Reforged/.codex/validation/environment-motion/` and
`D:/Codex/ReReleases/UTNT Reforged/.codex/work/environment-motion/`. Test packages stay under
`D:/Codex/ReReleases/UTNT Reforged/.codex/builds/`. These checks are not a complete campaign or multiplayer
performance certification.

## TNT02 wet-floor comparison

The lavafall courtyard was tested on an RTX 4080 with UZDoom 5.0.3, Vulkan,
2560 × 1331 and High effects. Both runs used the same player configuration,
seed 667, fixed heavy rain, and a stationary camera at (3908, 3739, −138)
facing 135° with 5° pitch. Enemies did not engage. Frame sampling began
after five seconds. Each configuration was measured once.

| Metric | Previous native wet mirrors | Wet-floor shader |
|---|---:|---:|
| Sample duration | 608.87 s | 609.84 s |
| Average FPS | 22.43 | 69.71 |
| Frame time, median | 42.83 ms | 14.80 ms |
| Frame time, p95 | 60.15 ms | 23.66 ms |
| Frame time, p99 | 72.98 ms | 28.85 ms |
| Slowest one-second window | 5 FPS | 39 FPS |

The shader run allocated zero wet mirror planes throughout the sample.
For a visual A/B on the same build, keep hardware plane reflections enabled
and toggle `UTNT_wetplanarmirrors` between 1 (native) and 0 (shader).

For a visibly smoother comparison, use the metal ledge METALF15 (sector 821)
beside the eastern lavafall. Place a free camera at (3991, 3994, −343 eye Z),
yaw 70.8°, pitch 15°, in heavy rain. Look across the ledge towards the lavafall.
The orange reflection falls just below it. In Fullbright, compare both modes
at equal strength, then set the slider to zero to isolate the wet base material.
The shader samples a static panorama, so exact alignment varies with viewpoint.

## Campaign source inventory

Generated by `tools/build_local_heat.py`; the shared build regenerates these tables
after map edits. These are source locations, not simultaneously active actors.

| Map | Floor volumes | Wall volumes |
|---|---:|---:|
| TNT02 | 438 | 240 |
| TNT03A1 | 0 | 24 |
| TNT03A2 | 421 | 0 |
| TNT03B | 4 | 16 |
| TNT04A | 12 | 18 |
| TNT04B | 653 | 1 |
| TNT04C | 418 | 0 |
| TNT04CN | 827 | 1524 |
| TNTLE | 421 | 532 |
