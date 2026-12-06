# UTNT performance and multiplayer

Minimum engine: **UZDoom 5.0.3** (since 2026-11-07), enforced by the production ZScript entrypoint. Original implementation dated 2026-09-12; older version numbers below identify historical test runs.

## Simulation ownership

The actual local actor flag is `CLIENTSIDE`. UZDoom accepts but ignores the legacy `CLIENTSIDEONLY` spelling. Named `Random` streams are still gameplay streams; cosmetic branches now use `CRandom`, `CFRandom` and local selection variants.

The conversion covers 361 legacy cosmetic classes, modern fire/steam/portal effects, both gore implementations, lava menisci, CRT probes, heat anchors, snow footprints and skyline models. Local actors are non-solid, non-shootable and excluded from the actor blockmap; debris keeps world-surface movement and animation. They do not receive network entity identities. Each peer can select different quality, distance and reduced-effects workloads.

Damage, AI, collision and attack scheduling remain shared, including damaging projectile descendants PBCluster and MiniFirePuff. Map-facing steam/fire/portal markers retain their shared TIDs and activation state for ACS. Cosmetic arguments use local randomness only when passed exclusively to a local effect. Native blood creation still has a short shared entry path.

Native replacements must retain the original client/shared domain. Blood, ice fragments, crushed gibs and teleport fog use shared bridges, then transfer color, render style, pointers and velocity to local visuals. Original DECORATE blood art remains the fallback when BLUDTYPE is absent. A local debris adapter preserves the native distributions for the existing Health=1 gib definitions. Native damage rolls remain shared.

## Consolidation

| Area | Change |
| --- | --- |
| Settings and emitters | One client runtime caches settings once per tic and maps source identity to fire, steam, rocket, portal and gore emitters. It owns both particle budgets and compacts dead entries once per second. |
| Gore | Replace inventory polling with local watchers. Modern and legacy persistent gore share a bounded cleanup pass; remove only registered gore types and clamp negative limits to zero. |
| Weather and heat | Reuse XY buckets to narrow candidates while retaining exact range, height, texture and visibility checks. Cache weather sprite sizes and view trigonometry. Pad heat candidate refresh for camera movement. |
| Environment canvas | Upload on wetness/reflection revisions, option/world changes or a one-second safeguard. Preserve byte quantization and row-run drawing. |
| Depth estimates | Reuse tracer and packed samples; resolve the containing sector once per batch. Camera, FOV and projected sample rectangle invalidate the cache. |
| Lava | Share plane/texture revisions per sector and update models only when relevant geometry or textures change. |
| Heat shader | Run only active passes. First/last role bits retain mask accumulation and final glow; pixels outside heat skip noise/glow work. |
| Relief shader | Reuse height texture size and mip selection during ray marching, refinement and shadows. Preserve bilinear filtering, signed UV wrapping, sample counts and material settings. |
| Skyline canvas | Upload glow data at most once per game tic, with world invalidation. |

Local particles still cost CPU/GPU time. Moving them out of shared simulation does not reduce shared gameplay inputs or guarantee a specific network bandwidth saving.

## Save/load

UZDoom skips non-static EventHandler.WorldLoaded on savegame restore. Persistent handlers therefore hold a transient client-runtime reference and reconstruct caches when it changes. Lava, CRT and skyline reconstruction removes stale render-only instances before installing the local pool. Saved wetness, weather clocks, foot state and mechanism grouping retain their persistent owners. Obsolete NashGore inventory class names remain loadable with their old polling disabled.

## Regression entrypoints

- `tools/test_four_player.py --players 8 --mod <package>`: eight real peers, different effect settings and local spawn counts, simultaneous respawn and disconnect; verifies actual local flags, network identity exclusion, shared gameplay classes, compatible replacements, registry reuse and spatial boundaries.
- `tools/test_source_coop.py`: both Source endings with opposing FX settings.
- `tools/test_steam_coop.py`: common activation with local steam options.
- `tools/test_cosmetic_lifecycle.py`: original-map pool counts and heat references after save/load.
- `tools/test_lava_lips.py`: moving floors, texture changes and save/load.
- `tools/test_environment_fx.py` / `tools/test_environment_contracts.py`: saved surface, foot and mechanism state.
- `tools/test_relief_uv.py`: signed/repeated UV oracle and floor views on Vulkan/OpenGL.
- `tools/check_engine.py`: engine completion, parsing, replacement-domain and thinker-list errors.

Artifacts stay under `D:/Codex/ReReleases/UTNT Reforged/.codex/`. The immutable before package is `builds/performance-multiplayer-before.pk3`, SHA-256 `c95210918a02cd242bfd6c0ac4aaa562de2d5658b51b3848812f5cee173d47bf`. Comparison builds retain its resources and isolate this task's code from concurrent material/map work. The shared integration package is built separately from the complete working tree.

## Measurements

Run `tools/profile_combat.py --mod <after> --compare <before> --renderers 1 --gore 1024 --repeats 2 --prefix performance-multiplayer`. Alternating AB/BA sequences in TNT02, TNTLE and TNT04CN report frame intervals, upper percentiles and shared actor counts at identical quality settings. This is a scripted weapon/effect workload, not an identical gameplay replay: removing cosmetic gameplay-RNG consumption changes later random sequences. It does not establish a guaranteed FPS gain for every view, machine or multiplayer session.

Measured on Ryzen 9 7950X / RTX 4080, Vulkan, uncapped rendering, quality 3, gore limit 1024, two runs per version/map. Values average the two run statistics; lower frame time is better.

| Map | Mean frame ms before / after | Reduction | p95 ms before / after | Shared actors before / after |
| --- | --- | --- | --- | --- |
| TNT02 | 4.026 / 2.954 | 26.6% | 5.762 / 4.375 | 3789 / 2754 |
| TNTLE | 7.628 / 4.285 | 43.8% | 12.567 / 7.789 | 5114 / 2060 |
| TNT04CN | 12.391 / 11.048 | 10.8% | 14.249 / 13.225 | 2785 / 1073 |

All twelve measurement runs completed without engine errors. TNT02 produced no kills, so that row primarily measures the environment/effects path. TNTLE reported 344 versus 343 kills; it is not a bit-identical combat replay. Shared actor counts exclude client actors and should not be read as total visible objects. Results: `D:/Codex/ReReleases/UTNT Reforged/.codex/validation/performance-multiplayer-profile-results.json`.

The extended eight-peer fixture passed 157 assertions on six peers, 158 on one, and 149 on the disconnecting peer. Both Source endings passed 57 assertions per peer; steam passed 14/12. Save/load restored TNT02's 9 lava lips, 158 CRT probes and 185 baseline skyline models; the isolated moving-lava fixture passed 12 assertions. These counts belong to the isolated comparison resources and can differ in the current integration maps.


Integration validation also passed all eight peers, both Source endings, the steam toggle test, four save/load runs (TNT02/TNTLE on Vulkan/OpenGL, six assertions each), and the moving-lava fixture (12 assertions). Current integration pools restore 9/158/256 lava/CRT/sky actors in TNT02 and 118/21/560 in TNTLE.

The integration environment fixture passed 20 assertions. The signed/repeated UV oracle passed all 243,200 sampled pixels on each of Vulkan and OpenGL; three floor views were captured per backend.

All three 1280x720 Vulkan floor views were pixel-identical between the before and optimized relief shader (zero differing pixels per view).


## TNT04A bridge audit — 7 October 2026

The reported bridge battle was reproduced with the current TNT04A map. Its two
combat factions contain 61 and 205 tagged enemies. The camera is placed at
(-1408, 6300, 160), looking across the battle, and sweeps a fixed yaw arc between
level tics 140 and 490. An isolated fixture calls the existing intro-completion
script to start the encounter; residual intro text remains identical in both
versions. This is a short, seeded battle benchmark, not a tester savegame replay
or a long-session leak test.

### Confirmed bottleneck and implemented changes

The older DECORATE trails were client-side but did not obey the effect quality,
reduced-effects or distance settings. One profiler sample contained 541 Imp smoke
actors, 583 Cacodemon trail actors, 413 miniature Cacodemon trails, 432 TT1 smoke
actors, 249 plasma trails and 129 Mancubus trails. The sprite workload, including
unmodified flying blood, dominated the sampled rendering workload.

`UTNTBudgetedTrail` now admits only a bounded number of live trail actors per
client: 768 / 384 / 192 at quality 3 / 2 / 1, and none at quality 0. Reduced effects
use the quality-1 limit. New trails outside the existing effect distance are
omitted; beyond 768 map units they may only enter while the total pool is below
half the cap, preserving capacity for nearby combat. Accepted particles retain
their existing animation and natural lifetime. Lowering quality limits new
admissions; it does not abruptly delete existing smoke. Destroying or expiring
an accepted actor releases its reservation, and save/load reconstructs the local
pool. The scope includes TT1 descendants, Imp/Bruiser/Pyrocannon smoke, Cacodemon,
Mancubus/Hectebus and plasma trails. Dense or distant combat can consequently have
less secondary smoke; the actual missiles, damage, impacts and monster AI are
unchanged.

Skyline and terrain-edge checks retain their immediate initial update and
eight-tic cadence, but use a wall-derived phase instead of all running on one
tic. TNT04A has 272 such actors. The benchmark measures both changes together;
it does not isolate a separate speedup for the scheduling change.

### Repeated measurements

UZDoom 5.0.3 (23 September build), Ryzen 9 7950X, RTX 4080, OpenGL, 960x540,
uncapped rendering, VSync off, clean test configuration with normal default
quality settings. Three runs per immutable package, alternating AB / BA / AB;
no simultaneous engine benchmarks. Each row averages the three per-run
statistics. FPS below is the reciprocal of the averaged median frame interval,
not an independently averaged FPS counter.

| Metric | Before | After | Change |
| --- | ---: | ---: | ---: |
| Median frame interval | 51.60 ms | 38.05 ms | 26.3% less |
| FPS corresponding to median | 19.4 | 26.3 | 35.6% more |
| 95th-percentile frame interval | 68.94 ms | 51.83 ms | 24.8% less |
| 99th-percentile frame interval | 81.67 ms | 66.75 ms | 18.3% less |
| Local actor count at tic 490 | 5,457 | 3,300 | 39.5% fewer |
| Shared actor count at tic 490 | 625 | 625 | unchanged in all six runs |
| Kills at tic 490 | 85 | 85 | unchanged in all six runs |

Before medians: 51.01 / 55.38 / 48.43 ms; after: 37.04 / 38.39 / 38.72 ms.
All six runs completed without engine errors. These are measurements of this
view and machine, not a guarantee for other maps, resolutions or beta testers.
Vulkan startup stalled before reaching the map on this machine, so this audit
has no Vulkan performance result and did not alter the user's graphics settings
or pipeline cache.

Reproduce with `tools/profile_bridge.py --mod <after.pk3> --compare <before.pk3>
--repeats 3 --renderer 0`. The runner stores package hashes, frame samples in logs,
per-run statistics, actor counts, profiler output and screenshots under `.codex/`.
Results: `D:/Codex/ReReleases/UTNT Reforged/.codex/validation/oct-bridge-final.json`.
Before SHA-256: `88f88cabf2a745a5b30a09d931eb30288a62d34f19e6e78a32325c35e573974a`.
After SHA-256: `896380ee804098a53138112145c649cab68a0e991cbd67f82c936d12d1d21fc7`.

The native `tools/test_legacy_trail_budget.py` fixture passed 61 assertions:
all quality limits, reduced effects, near/far admission, distance rejection,
13 actual trail families, local network ownership, intact shared damaging
projectiles, reservation reuse, natural expiry and save/load recovery. Existing
cosmetic lifecycle tests also passed six assertions each in TNT04A and TNT02,
including restoration of skyline, lava, CRT and heat pools.

### Remaining candidates and tester evidence

- Flying blood and gore remain a substantial part of the client actor workload.
  The persistent-gore cap does not bound every transient blood trail. Measure a
  long, blood-heavy battle before changing its appearance or cleanup policy.
- Distance blur can perform 456 depth traces per changing view plus multiple
  screen passes. Disabling it, heat or glow individually did not establish a
  dominant cost in exploratory bridge runs; they are not disabled by this fix.
- Wet-floor and CRT reflections still warrant measurements in the previously
  reported TNT02 exterior and TNT03A1 monitor room. Their existing capture limits
  and weather exclusions do not prove that every reflective view is affordable.
- Relief shaders are a possible GPU cost at higher resolutions; the bridge test
  does not justify reducing their authored quality globally.

For the next tester report, retain the exact build, savegame, map/position,
viewing direction, renderer, resolution, GPU/CPU and time until the drop. Compare
`stat rendertimes` and `stat renderstats` from that same view, with one setting
changed at a time. `profilethinkers -t 20` and `profilecsthinkers -t 20` record the
shared and local thinker workloads; let another tic run after these commands.
A before/after savegame or short movement route is preferable to unrelated FPS
screenshots. The new bridge runner provides a repeatable first reference case.

### Packaging and workspace scope

All five changed runtime resources live in editable `tutnt/` sources; the new
fixtures are tests only. Packaging uses the existing snapshot packager without
regenerating authored scenery or maps. Legacy package transformations remain:
TEXTURES module flattening, generated precache declarations and build metadata.
These pre-existing exceptions mean a literal source ZIP is not claimed equivalent
to the integration package. The packaged runtime changes are checked byte for
byte against their production sources.

The layout checker reports 15 pre-existing UDB `.dbs`, autosave and backup files
under `tutnt/maps/`. This audit did not create, move or delete those editor files;
its own temporary files stay under `.codex/`.


## Adjustable particle detail distance — 7 October 2026

The performance submenu now includes **Effect detail distance**. Each client can
adjust full / half / minimum particle-density distances, enable or disable the
gradual reduction, change the existing outer effect distance, and restore the
recommended distances. The menu and tooltips are available in English, German,
Spanish and French. Existing visual presets keep these three custom thresholds;
their existing quality and sight-distance choices still apply.

| Local user setting | Default | Menu range |
| --- | ---: | ---: |
| `UTNT_fxgraduated` | true | on/off |
| `UTNT_fxfull` | 768 | 128–8192, step 64 |
| `UTNT_fxhalf` | 1536 | 192–12288, step 64 |
| `UTNT_fxminimal` | 2048 | 256–16384, step 64 |
| Existing `UTNT_lod` | 2048 | existing distance choices |

These values are map units measured from the local viewing camera. Emission
probability is 1 up to the full-detail distance, smoothly approaches 0.5 at the
half-detail distance and 0.25 at the minimum-detail distance, then stays at 0.25.
The outer effect distance takes precedence: emission probability also smoothly
falls to zero over its final 128 units (or one eighth for shorter ranges). Thus,
at the default outer limit of 2048 there are no new optional particles, even
though the unconstrained minimum-density anchor is also 2048. Raising the outer
limit exposes the quarter-density plateau. The enable switch bypasses the new
smooth reduction but retains quality, budgets and the outer range limit.

Thresholds are cached once per tic. Runtime validation clamps console inputs and
keeps the half and minimum thresholds at least 64 units beyond their predecessor;
crossed sliders cannot produce division by zero or inverted density. The menu
tooltip explains the ordering and outer limit. Restoring recommendations resets
these distances, enables reduction and restores the outer range to 2048 without
changing overall quality or unrelated graphics options.

The admission decision runs at particle birth using a dedicated cosmetic random
stream. Existing particles keep their natural lifetime when a threshold changes
or the camera moves. No probabilistic test runs in a particle's visibility/lifetime
check. There are no additional per-particle line-of-sight traces.

Coverage: legacy projectile smoke/trails, legacy MCBlood particles and flying
blood trails, modern NashGore blood particles 1/2, ambient smoke and embers,
fire's optional smoke/embers, Lost Soul embers, pressure-steam births, rocket
smoke/flame trails, impact/electrical sparks and optional industrial explosion
smoke/teleport fragments. Existing quality-specific core fire/steam policies
remain in force. The invisible Cacodemon trail controller is not sampled twice;
its two visible children make individual decisions. Discarded sparks do not
consume the shared emission allowance. Large industrial secondary particles use
their world-space size to retain detail longer, within the unchanged outer limit.

Actual missiles, damage areas, monster AI, boss attacks, primary impact flashes,
explosion flame cores and rocket nozzle cores are not subject to this new
probability. Persistent corpse/gib policy, weather, mirror captures and material
shaders are outside this particle pass. Local density choices do not change
shared combat simulation.

Regression entrypoint: `tools/test_distance_fx.py --mod <package> --renderer 0`.
The fixture checks density anchors, monotonicity, continuity, outer fading, size
handling, actual near/far actor admission and client ownership for six families,
retention of existing smoke and impact cores, immediate shorter/longer/crossed
settings, opt-out, the menu reset and save/load recovery. Menu screenshots are
captured in all four languages. `tools/test_legacy_trail_budget.py` additionally
checks quality budgets, natural expiry and shared damaging projectiles with
cosmetic quality disabled. Local evidence lives in `.codex/validation/distance-fx.json`
and `distance-menu-*.png`. No additional FPS percentage is promised solely from
the density reduction; rendering cost depends on how much combat is distant.

Validation: 43 native distance assertions and all four menu captures passed on
UZDoom 5.0.3/OpenGL. The existing legacy-trail suite passed all 61 assertions;
14 localization unit tests, definition-table consistency and the four-font
689-file check passed. Menu labels and tooltips were visually reviewed at
960x540 in all four languages.

A supplementary TNT04A bridge AB/BA check (two runs per version, same OpenGL
setup as above) compared the previous capped-trail implementation with this
distance pass. Mean per-run medians were 44.14 / 41.14 ms and p95 values
61.89 / 59.24 ms; local actors averaged 3262 / 2788. All four runs
retained 625 shared actors and 85 kills. The small timing difference is not
strong evidence of an additional general FPS gain; the actor reduction is clear.
Results: `.codex/validation/distance-fx-bridge.json`.

## UZDoom 5.0.3 baseline (2026-11-07)

UTNT now declares `version "5.0.3"` in `tutnt/zscript.zc`. UZDoom compares this
against its full major/minor/revision version before compiling the mod and tells
users of older releases to upgrade. The normal package validation consequently
also rejects an older build engine. This requirement applies equally to the
source tree and the packaged game; no runtime dependency lives under `.codex/`.
All cooperative peers should use the same engine version and package.

The assessment compares the official 5.0.1 and 5.0.3 tags, rather than development
branch features. [5.0.2](https://github.com/UZDoom/UZDoom/releases/tag/5.0.2)
adds rendering-time diagnostics and fixes model-animation queries, automap,
notification layout and console text handling. [5.0.3](https://github.com/UZDoom/UZDoom/releases/tag/5.0.3)
fixes a save-loading regression: automap `bigstate` written as an integer by older
versions can again be read after the field became Boolean (`15ee086`). These are
engine corrections; duplicating them in UTNT scripts would not help.

The corrected skeletal/decoupled-animation entrypoints (`CalculateAnimation*`,
`GetBoneFramePose`, `GetNamedBoneFramePose`, `GetAnimStartFrame`, `GetAnimEndFrame`,
`GetAnimFramerate`) have no callers in UTNT's runtime scripts. Its state-driven
voxel presentation and texture/shader animation do not need migration to those
APIs. The SBARINFO time-anchor workaround is retained: the upstream fixes do not
establish that its TIME alignment issue has been corrected. No shader, weather,
reflection or particle-performance improvement is attributed to this patch release.

UTNT Options > Performance and presets > Performance diagnostics exposes native
`stat rendergraph` and `stat rendertimes` toggles, in all four supported languages.
They are off in a fresh engine session and do not change effect quality. Close
the menu after toggling to inspect the live view; activate the same entry again
to turn it off. The graph plots rendering time, not total simulation frame time;
its fixed 20 ms scale can draw larger spikes beyond the graph area. For a slowdown report, include the
map/position, engine version, effect settings and a screenshot with detailed
render timings. Compare the same view with the relevant effect disabled. The
new diagnostics are measurement aids, not a claim of faster rendering.

`tools/test_engine_baseline.py --mod <package> --old-engine <5.0.2 executable>`
checks rejection by the actual old engine, activates both native menu items twice,
verifies the registered statistics become active and inactive, and captures the
menu and graph in English, German, Spanish and French. Save/load reconstruction
uses `tools/test_cosmetic_lifecycle.py`; artifacts remain under `.codex/validation/`
and `.codex/logs/`.

Validation on 2026-11-07: UZDoom 5.0.3 compiled the full package; actual 5.0.2
rejected its ZScript directive. The four localized native-menu runs passed 16
action assertions and verified both statistics on/off; menu captures were checked
visually. TNT02 and TNT04A save/load tests each passed all six lifecycle
assertions. An actual TNT02 save from 5.0.1/the previous integration package loaded
with the new package on 5.0.3: automap `bigstate` changed from integer to Boolean,
saved player flags were retained, and map time continued from 104 to 205 tics.
That test retains the `tutnt.pk3` filename, because UZDoom checks saved resource
names; a differently named test package is correctly rejected as missing content.
This is targeted save compatibility, not a guarantee for arbitrary older mod builds.

Runtime checks used OpenGL on the local RTX 4080. This task does not establish a
Vulkan regression result or an FPS gain. Localization coverage (1,000 keys in each
language), 14 localization unit tests, 689 font files and generated definition
checks also pass. The local ignored build configuration now selects the installed
5.0.3 executable; its previous path still pointed to a separate 5.0.1 installation.
No engine binary or machine-specific path is committed. Evidence:
`engine-baseline.json`, `uzdoom503-load-legacy.json`, `cosmetic-lifecycle.json`
under `.codex/validation/` and matching `.codex/logs/` files.

## TNT04A bridge blood trails, 19 November 2026

Low FX quality and Reduced Effects retain the flying blood drop, impact sound and floor splat. They skip spawning the secondary translucent ribbon behind each drop. Medium and High keep the existing ribbon and its distance settings. The emission decision reads the player's effective FX quality on the client.

The first bridge profile sampled 598 flying-blood actors and 304 ribbon actors. Removing the ribbon experimentally at normal detail reduced p95 in three paired runs. Two alternatives that thinned the ribbon at normal detail had mixed frame-time results, so the change applies only to the lower-detail settings.

Four alternating pairs on UZDoom 5.0.3, Vulkan, Ryzen 9 7950X and RTX 4080 at 960×540 used the seeded bridge fixture with Reduced Effects enabled on both builds. The table averages each run's statistic. Ranges show the individual runs.

| Reduced Effects | Previous | Updated |
| --- | ---: | ---: |
| Median frame time | 17.88 ms (17.65–18.14) | 16.39 ms (15.80–16.84) |
| p95 frame time | 24.05 ms (23.74–24.42) | 22.70 ms (21.88–23.31) |
| p99 frame time | 35.46 ms (33.94–36.17) | 35.87 ms (32.02–38.76) |
| Local actors at tic 490 | 2,525 | 2,325 |

Median and p95 improved in all four pairs. The largest frame spikes remain. An additional three pairs with default effects gave 24.25 / 24.37 ms median, 32.64 / 32.25 ms p95 and 42.69 / 43.02 ms p99 (previous / updated). All fourteen comparison runs reached 625 shared actors and 85 kills at tic 490.

Reproduce with `tools/profile_bridge.py --renderer 1 --reduced-effects --repeats 4 --compare <previous.pk3> --mod <updated.pk3> --label bridge-reduced`. Omit `--reduced-effects` for the default preset. Raw results are in the project's local `.codex/validation/bridge-nov19-reduced-final.json` and `bridge-nov19-default-final.json`.

The final effect switch passed 21 targeted quality, client-ownership and save/load assertions, six pool-restoration checks on each of TNT04A and TNT02, and the four-peer regression with different local settings (91 / 91 / 92 / 87 assertions).

## TNT02 rain and wet-floor profiling

Run from the repository root with two immutable packages and the same engine and IWAD.

```text
python -B tools/profile_wet_floors.py --engine <uzdoom.exe> --iwad <DOOM2.WAD> --before <previous.pk3> --after <current.pk3> --quality 1 --repeats 2
python -B tools/profile_wet_floors.py --engine <uzdoom.exe> --iwad <DOOM2.WAD> --before <previous.pk3> --after <current.pk3> --quality 3 --repeats 2 --reflection-control
```

The fixture places the player at (3908, 3739, −138), looking across the lava at 135 degrees. It advances the weather clock to peak rain. After 24 seconds of map time the probe records ten seconds of frame intervals and validates the rendered camera pose throughout the sample. Paired runs alternate order, use an isolated config and fixed RNG seed, and write screenshots, raw intervals, median, p95, p99, wet-floor counts and exposure checks under `validation/wet-floor-profile/lava-courtyard/quality-<n>` in the project work directory. The optional control disables native plane reflections engine-wide while rain and wet shading remain enabled. The Low preset only suppresses the additional UTNT rain mirrors.

On 27 November 2026 the fixed-view run used UZDoom 5.0.3, Vulkan, an RTX 4080 and a 960 × 540 view. Builds were `a53162af1f49` and `401d2ce37cc5`. Each pair below gives the two independent runs in milliseconds.

| Effect quality and build | Median | p95 | p99 |
| --- | --- | --- | --- |
| Low, before | 16.03 / 12.96 | 21.82 / 20.39 | 35.88 / 26.57 |
| Low, after | 7.11 / 6.75 | 12.07 / 12.26 | 23.41 / 22.51 |
| High, before | 43.78 / 34.92 | 58.57 / 48.18 | 115.61 / 102.74 |
| High, after | 38.92 / 35.13 | 51.82 / 51.62 | 100.13 / 116.20 |

All eight samples had zero measured camera deviation and 21,058 exposure checks. The Low runs cut the mean of the two median frame times by 52%. High retained five reflecting floors on two planes. Its frame-time ranges overlap. The handler indexed 428 eligible floors among 3,169 bound surfaces, and the canvas could skip 11,861 cells at the sampled instant. These short peak-rain runs do not establish a fix for a prolonged five-FPS stall. A save from the previous build retained wetness, native reflectivity toggled off and back on across camera travel, and a two-peer test with different local options found zero wet-cell counter mismatches on both peers.

## Campaign frame times, 4 December 2026

UZDoom 5.0.3 on a Ryzen 9 7950X and GeForce RTX 4080 (621.47), 960 × 540, normal Reforged FX (quality 3), VSync off, uncapped. The before package was built from the clean working tree at `af9bee10d`, SHA-256 `62bacfad3423f3595d2283bce288fc376f41c32d7c007aac2ce386d1da323a94`. Each process used seed 667. The OS and driver caches were retained between launches. A/B and B/A order alternated. Timings are intervals between rendered frames. Rates count frames above the indicated threshold per minute of sampled time. Ranges give per-run p95.

| Scene | Renderer | Pairs | Median ms A/B | p95 ms A/B | p99 ms A/B | >33.3/min A/B | >50/min A/B | p95 range ms A/B |
|---|---|---:|---:|---:|---:|---:|---:|---|
| TNT04A bridge wave | OpenGL | 4 | 25.73 / 24.28 | 32.25 / 30.78 | 45.03 / 42.22 | 98.98 / 76.46 | 9.00 / 7.50 | 31.55–33.47 / 30.31–31.79 |
| TNT04A bridge wave | Vulkan | 4 | 21.53 / 19.45 | 27.35 / 25.44 | 39.35 / 37.53 | 59.99 / 50.98 | 6.00 / 6.00 | 26.15–28.68 / 24.75–26.05 |
| TNT02 peak rain, first lightning | OpenGL | 4 | 17.27 / 15.08 | 25.00 / 19.41 | 100.84 / 28.39 | 78.66 / 0.00 | 44.95 / 0.00 | 22.98–26.91 / 18.74–20.36 |
| TNT02 peak rain, first lightning | Vulkan | 4 | 13.53 / 9.26 | 20.01 / 16.53 | 79.30 / 25.02 | 48.76 / 0.00 | 45.01 / 0.00 | 19.33–20.45 / 16.20–16.80 |
| TNT02 sustained courtyard rain | OpenGL | 4 | 17.53 / 16.31 | 22.25 / 21.38 | 31.05 / 28.86 | 22.50 / 1.50 | 18.00 / 0.00 | 21.81–22.77 / 20.82–22.25 |
| TNT02 sustained courtyard rain | Vulkan | 6 | 9.30 / 9.82 | 18.63 / 18.13 | 27.60 / 25.09 | 24.99 / 6.00 | 22.00 / 0.00 | 17.25–20.96 / 15.99–22.82 |
| TNT01 fixed door route | Vulkan | 4 | 3.28 / 2.06 | 4.76 / 3.02 | 9.95 / 4.13 | 0.00 / 0.00 | 0.00 / 0.00 | 4.52–5.08 / 2.83–3.49 |
| TNT04CN attack / beam | OpenGL | 4 | 11.36 / 8.83 | 16.44 / 13.82 | 19.10 / 15.73 | 0.00 / 0.00 | 0.00 / 0.00 | 15.86–17.72 / 13.50–14.05 |
| TNT04CN attack / beam | Vulkan | 4 | 7.05 / 4.07 | 11.52 / 7.19 | 13.45 / 9.30 | 0.00 / 0.00 | 0.00 / 0.00 | 9.84–13.12 / 7.05–7.30 |
| TNT03A1 monitors in view | OpenGL | 4 | 5.74 / 3.58 | 9.80 / 6.81 | 15.82 / 11.39 | 50.33 / 40.22 | 45.29 / 40.22 | 9.26–10.68 / 6.53–7.41 |
| TNT03A1 monitors in view | Vulkan | 4 | 4.91 / 2.28 | 8.32 / 4.22 | 14.61 / 6.90 | 60.30 / 60.24 | 60.30 / 60.24 | 7.25–8.74 / 3.79–4.53 |
| TNT04C attack / beam | OpenGL | 4 | 7.65 / 6.96 | 12.02 / 10.66 | 14.03 / 13.83 | 0.00 / 0.00 | 0.00 / 0.00 | 11.62–12.23 / 10.26–11.31 |
| TNT04C attack / beam | Vulkan | 4 | 4.38 / 3.55 | 6.28 / 5.22 | 9.90 / 8.94 | 0.00 / 0.00 | 0.00 / 0.00 | 5.75–6.99 / 4.95–5.50 |

The distance mask still uses all 456 current geometry and actor samples. Short probes reduce blockmap traversal in enclosed views. A miss takes the original full-range trace. A diagnostic traced 183,312 rays by both methods across TNT04A, TNTLE, TNT02 and TNT04CN and found identical hit types, distances and quantized mask values. In a separate test, alternating trace order on the very same rays reduced the measured time per 456 samples from 1.67 to 0.41 ms on the bridge, 1.06 to 0.18 ms in TNTLE and 3.32 to 0.19 ms in heavy rain. These are trace timings within a frame. TNTLE showed a smaller, variable change in overall frame time. The bridge remains dominated by sprite drawing and lighting.

TNT02 previously composed and uploaded full skybox faces on first use of a lightning state. A one-patch alias now shares each original 768 × 768 face. A small secondary texture carries the direction and brightness for the existing material program. In the isolated four-pair Vulkan test, both viewpoints had three frames above 50 ms per baseline run and zero in each updated run. The tree window lasts four seconds and the courtyard window six. These rates describe the first flash. The later courtyard window covers ten seconds and reports steady rain separately.

The two continuous Vulkan sessions each ran for over 15 minutes. The peak-rain camera sweep recorded p95 of 15.87 / 17.69 / 17.37 / 16.17 ms before and 18.76 / 20.15 / 19.38 / 15.98 ms after the change, in chronological order. Across 4 additional independent A/B launches of the same sweep, p95 was 17.70 / 17.17 ms. This route and the stationary first-flash benchmark cover different workloads.

On the bridge, the combat groups still had survivors at 150 seconds in the stationary test. A separate armed-player run cleared both tagged groups with the project BFG and returned to the original camera. The updated package's p95 was 27.78 / 19.39 / 19.80 ms during dense fighting, before the player intervened, and after the fight, respectively.

The TNT03A1 room has no CAM_T monitor feeds on its walls. The CRT capture diagnostic recorded 141 refresh requests during the route, versus 4 when each probe was captured only once. Monitor-facing p95 was 4.07 / 4.29 / 3.75 / 3.87 ms for regular capture, held captures, reflections disabled and the entire CRT material effect disabled, respectively (one diagnostic run each). The capture request counter measures draw submissions. These diagnostic samples vary and are kept separate from the paired production timings.

Both Source maps passed battle and finale tests with save/load. Two live peers with different local effect options each passed 57 assertions. Native comet cues were photographed at three fixed times per arena. The peak absolute channel-mean difference in the measured image region was under 0.3 on an 8-bit scale. A save created on the before package with an active lightning state also loaded on the updated package.

The first survey of the monitor room contained one 2.15 s frame. With the driver cache warm, spikes around 0.1 s still occurred when the screens first came into view. The camera diagnostics did not isolate a repeatable saving from suppressing refreshes. The wet-floor diagnostic found 428 eligible surfaces and zero reflected planes at the courtyard camera. It cannot establish the cost for another view with active reflections.

The archive audit checks every runtime file against the editable tree and the measured candidate. Packaging folds the texture-definition modules into the runtime table, adds model precaching to MAPINFO and writes the two build-identification entries. The campaign maps are byte-identical between the measured before and after packages.

Campaign controls, raw frame arrays, wave and weather counters, paired ranges and commands are archived locally in `.codex/validation/runtime-20261203/` and `.codex/work/runtime-20261203/REPRODUCE.md`. The two Source variants use their continuous beam and the native ACS comet wind-up as separate visual cues. [Distance Blur](UTNT_DISTANCE_BLUR.md) · [TNT02 thunder](UTNT_THUNDER.md).

## TNT04A bridge blood spray experiment (2026-12-04)

In three frozen views of the native bridge wave, hiding all blood and gibs saved 3.03, 3.85 and 4.03 ms of median frame time on Vulkan at 960 × 540. Hiding smoke saved −0.32 to 0.92 ms, and hiding projectile trails saved −0.13 to 1.65 ms. Hiding just the secondary blood trail saved 0.51, 1.71 and 2.47 ms. Settled splats also cost 2.45 ms in the last view.

The guarded experimental build allowed two overlapping emissions from the same distant blood drop to share a sprite with Vulkan selected and at least 1920 × 1080 pixels of output area. During dense spray, samples must be two tics apart, within 12 map units of each other and in the same sector. The source must be at least 384 units from the camera and within effect range. The first sprite grows by 18% and holds its current frame for two more tics. FX quality 2 and 3 allow merging. Lower detail and reduced effects retain their existing code. Collision, damage, blood impacts and floor splats follow the original paths.

The unrestricted prototype reduced the mean number of live trail sprites from 407 to 275 and the peak from 789 to 545 in 70 samples of the wave. At 1080p on Vulkan its p95 improved by 3.5% across separate launches and by 3.9% across map restarts within one process. Results on OpenGL and at 540p were inconsistent. At 540p on Vulkan the prototype produced more frames over 50 ms in three series, including a reverse-order retest. The guarded experiment kept the original emission path for these configurations. In the guarded Vulkan 1080p comparison, the mean count fell from 397.8 to 307.8 and the peak from 747 to 558. TNTLE had zero live secondary trail sprites at all 70 observations.

UZDoom 5.0.3, Ryzen 9 7950X, GeForce RTX 4080 (621.47), normal Reforged FX (3), uncapped, VSync off, seed 667. Four independent package pairs per setting, extended to eight at 1080p on Vulkan to cross both launch orders with both map orders. Each engine process ran both maps. The order of maps and packages alternated. Values are averages of per-run percentiles. Hitches count frames over 50 ms per minute of sampled time.

| Scene | Renderer | Resolution | p95 before / after, ms | Change | Hitches/min before / after |
|---|---|---|---:|---:|---:|
| TNT04A bridge | OpenGL | 960 × 540 | 46.66 / 46.66 | -0.0% | 63.0 / 51.0 |
| TNT04A bridge | OpenGL | 1920 × 1080 | 46.56 / 47.02 | +1.0% | 79.4 / 56.9 |
| TNT04A bridge | Vulkan | 960 × 540 | 33.30 / 31.82 | -4.4% | 15.0 / 12.0 |
| TNT04A bridge | Vulkan | 1920 × 1080 | 34.95 / 34.34 | -1.8% | 22.5 / 14.2 |
| TNTLE combat | OpenGL | 960 × 540 | 38.92 / 39.07 | +0.4% | 26.3 / 17.5 |
| TNTLE combat | OpenGL | 1920 × 1080 | 39.02 / 37.65 | -3.5% | 18.8 / 6.3 |
| TNTLE combat | Vulkan | 960 × 540 | 22.42 / 23.27 | +3.8% | 0.0 / 0.0 |
| TNTLE combat | Vulkan | 1920 × 1080 | 24.91 / 24.17 | -2.9% | 0.6 / 1.4 |

The guarded trial remains an experimental package. Across eight independent Vulkan 1080p pairs on the bridge, p95 fell from 34.95 to 34.34 ms (1.8%) and frames over 50 ms fell from 22.48 to 14.23 per minute. In four additional pairs inside a warm renderer process the direction reversed. P95 rose from 30.41 to 36.37 ms, p99 from 42.17 to 58.34 ms and frames over 50 ms from 11.99 to 31.51 per minute. The 15% p95 target was missed. The production tree retains the original blood effect because the candidate did not reliably reduce whole-frame hitches. The eight Vulkan TNTLE pairs shifted p95 by 2.9% in the favorable direction despite zero observed secondary trail sprites in the control scene.

The frame hitch and the cost of drawing blood were also tested independently. In a separate room with sound enabled, the slowest frame in the first second after the first 20-pellet hit took 7.42 ms on Vulkan at 540p and 9.78 ms on OpenGL at 1080p in the original build. The same target with blood disabled took 2.38 and 3.30 ms in the diagnostic build. On the bridge, the camera sweep still produced 106.9–122.2 ms Vulkan frames and 131.2–132.2 ms OpenGL frames with secondary ribbons suppressed and the tested blood and gib sprites hidden. The larger bridge hitch remains open.

Full frame intervals, p99, hitch rates, ranges, same-tic images, save/load and two-peer checks are archived locally under `.codex/validation/bridge-fx-dec04/`. Reproduction commands are in `.codex/work/bridge-fx-dec04/REPRODUCE.md`.

The existing bridge profiler can now save each rendered interval with its ending world tic. Use the same package and settings for the original sweep, a sweep shifted forward by 21 tics, and a fixed view. Each trace is written to the local validation directory.

```powershell
python -B tools/profile_bridge.py --renderer 1 --resolution 960x540 --repeats 1 --trace-frames --label bridge-original
python -B tools/profile_bridge.py --renderer 1 --resolution 960x540 --repeats 1 --trace-frames --sweep-start 119 --label bridge-shifted
python -B tools/profile_bridge.py --renderer 1 --resolution 960x540 --repeats 1 --trace-frames --sweep-start -1 --label bridge-fixed
```

With the normal sweep the longest frame around tic 140 took 104.9 ms on Vulkan and 102.1 ms on OpenGL. Moving the sweep forward also moved the spike (91.4 and 84.8 ms). Holding the view fixed yielded 38.3 and 44.5 ms in the original window. These are controlled single-route comparisons. They isolate the change in view as a trigger but do not distinguish texture uploads, shader work and scene traversal.

## TNT04CN terrain and Source stalls, 6 December 2026

The rift has 3,523 decorative edge models. The existing effect-distance setting now controls the 3,378 terrain trims with a render radius of at most 256 units. UZDoom tests distance from the active render viewpoint, including portal views. The default range is 2,048 units. All 88 skyline pieces and 57 longer terrain spans keep their original draw range. The change only affects the small models' visibility.

Terrain-edge setup now registers each ceiling-glow slot through a local lookup. The first accepted edge still determines the sector for each slot. In two Vulkan runs per version from the same TNT04CN save, installing 3,523 edges and 444 slots took 26.6-27.4 ms before and 24.6-25.0 ms after. The full reload interval still measured about 1.3 seconds. Recorded positions, health, kill counts and the boss trigger matched in all four runs.

Both Source arenas now build the lookup for original and animated beam materials once during setup. In TNT04CN the scan identified the same 80 beam sides among 16,731 sidedefs. Instrumented Vulkan timings for this function ranged from 807 to 1,139 ms before and 0.21 to 0.32 ms after.

A separate stall can occur when all three Guardian spawn spots are occupied. Script 134 used to restart immediately after a failed spawn and create teleport fog on each attempt. In a controlled TNT04CN test, a probe yielded on the thirteenth attempt in each of eight successive blocked tics. The production scripts now yield for one tic on failure and create fog only on success. Both arenas replenished three Guardians when the blockers were removed.

### Frame times

UZDoom 5.0.3, RTX 4080, Ryzen 9 7950X, 1280 × 720, uncapped, VSync off, fixed seed 667. Four positions were sampled for four seconds each while panning through 50 degrees. The last position also started the Source encounter and fire attack. Intervals include the jump into each view. Vulkan values are the medians of three per-run statistics for each version, in baseline/candidate, candidate/baseline, baseline/candidate order. The frame-time comparison isolates the terrain and beam-lookup changes. The blocked-spawn case was tested separately.

| TNT04CN view | Vulkan median, ms before → after | Vulkan p95, ms before → after | OpenGL median, ms before → after (one pair) |
| --- | ---: | ---: | ---: |
| Player start | 34.02 → 26.40 | 46.06 → 34.80 | 44.89 → 30.65 |
| Upper rock shelf | 22.10 → 17.60 | 28.59 → 24.47 | 34.34 → 24.46 |
| Lower lava island | 31.21 → 24.25 | 40.32 → 30.59 | 43.49 → 30.44 |
| Source fire attack | 10.80 → 10.22 | 18.65 → 17.85 | 13.74 → 11.62 |

One candidate Vulkan run recorded a 2.54 s interval on entering the boss view. The other two recorded maxima of 140 and 150 ms there. In two additional runs with the camera move and attack separated by two seconds, the largest intervals were 23.6 ms on entry and 129.7–134.0 ms during the attack. The cause of the 2.54 s outlier remains open. OpenGL boss p95 was 19.99 → 20.65 ms in its single pair. The route covers selected views and one attack. Raw frame intervals and the per-run summary are in the local `.codex/validation/tnt04cn-perf-dec06/` directory.

### Exterior lava rims and first objective notification

The first outdoor view submitted 4,164 wall surfaces and 2,399 sprites, models and particles in a native Vulkan renderer snapshot. Disabling the narrow rounded lava rims in a diagnostic run reduced median frame time at all three overlooks. TNT04CN now applies the existing effect-distance setting to 428 of its 432 four-unit lava rims. The four longest spans keep their full render range. At the default 2,048 units, the renderer skips distant short models before sprite setup. The underlying lava falls, floor materials, dynamic lights and map geometry remain active.

The comparison used UZDoom 5.0.3, a Ryzen 9 7950X and an RTX 4080 at 1280 × 720, with uncapped frame rate, VSync off and seed 667. Four independent Vulkan launches used the order final, baseline, baseline, final. Each value is the average of the two per-run statistics for that package. Each camera pans through the same view. The first ten tics after each camera jump are excluded. OpenGL used one package pair.

| TNT04CN view | Vulkan median, ms before → after | Vulkan p95, ms before → after | OpenGL median, ms before → after |
| --- | ---: | ---: | ---: |
| Player start | 17.68 → 12.25 | 22.45 → 18.36 | 24.47 → 16.38 |
| Upper rock shelf | 11.39 → 5.53 | 16.09 → 10.79 | 18.93 → 7.98 |
| Lower lava island | 17.35 → 10.37 | 21.45 → 15.45 | 23.53 → 13.84 |

A separate ten-second moving camera pass across the three positions measured 15.61 → 9.15 ms median and 26.56 → 20.86 ms p95 on Vulkan (one pair).

Two exact replays of the older Vulkan test package and encounter sequence peaked at 130.2 and 156.9 ms. The historical 2.54 s interval did not recur. In two diagnostic variants the first objective notification, Guardian activation, health bar, moving floor and music were separated in time. Reversing their order moved the 128 ms stall with the notification. First drawing the composite frame caused the reproducible pause. The completion plaque now draws nine rectangles directly from the original atlas. With the actual entrance trigger and audio enabled, the peak fell from 133.7 ms to 37.8 ms in the final package. A separate cold boss-shader variant took 95.9 ms at first sight. The evidence does not establish a cause for the multi-second outlier.

The two cosmetic Source fire trails use client randomness and the existing distance and quality budget. The damaging projectile and its attack schedule remain in the shared simulation. Raw intervals, transition probes, screenshots and package verification are stored locally under `.codex/validation/tnt04cn-boss-hitch/`.

The first super shotgun pickup in a recorded TNT04CN opening produced a separate stall as the HUD prepared the metal plaque background. The same movement and combat inputs produced a 45.3 ms frame with the original package. Omitting only the background in a diagnostic run reduced it to 13.0 ms. Omitting the icon or the text left it at 45.8 and 48.2 ms respectively. The HUD atlas now stores the same 1,672 × 941 RGB pixels in an uncompressed TGA, and the package stores this entry without ZIP compression. This trades about 3 MB of package space for lower first-use latency. Two paired passes with the full integration PK3s measured 45.7 and 46.9 ms before the change, and 16.8 and 16.9 ms afterwards. These are the longest frame intervals across the twelve tics around the pickup, using UZDoom 5.0.3 with Vulkan at 1280 x 720. Recorded positions, health and kill counts matched in every pass. With the HUD change alone, the first shotgun hits still exceeded 50 ms.

On the same recorded route, the first shotgun and super shotgun hits triggered contact sparks and smoke. Preparing their sprites from two larger atlases stalled both weapon impacts. The package now stores the same 64 x 80 spark and four 627 x 627 smoke frames as individual uncompressed images. The original atlases still serve their other effects. In two Vulkan runs per package, the longest frame around the shotgun hit fell from 61.7-64.0 ms to 21.9-28.7 ms. The super shotgun hit fell from 54.2-54.5 ms to 20.7-23.0 ms. All 28 recorded particle samples matched in kind, position and dimensions. Fixed-camera comparisons with dynamic lighting enabled matched pixel for pixel in both lava-island views. The difference at the start was smaller than the variation between two baseline runs. A rapid turn in the opening still produced repeatable frames above 33.3 ms with that package.

Three slow frames occurred when outdoor fire smoke entered view during the first turn. Each frame coincided with about 1.2 MB of reads by the game process. Sampling the game package's read position placed the original smoke atlas in all three windows. Isolating fire, steam and ambient-water sprites identified the fire effect. Its four sprites now reuse the exact existing smoke crops with their original offsets. Two pairs of fresh Vulkan runs peaked at 37.7 and 38.1 ms during the turn before the change, and 22.7 and 23.1 ms afterwards. All nine sampled smoke particles matched in variant, position and size. In both comparison frames, the 99th-percentile RGB channel difference was zero. In the opening gameplay segment (tics 36-210), the optimized package measured 22.7 and 22.8 ms at the 99th percentile. A single 45.9 ms frame at tic 141 occurred in one run.

On the upper approach to the Source, the first visible flames caused the game to read the fragment atlas three times in one frame. Four shared, pixel-identical image crops now supply all twelve flame sprites with their original offsets. In two fresh runs per package, the maximum frame time at that spot fell from 62.6 and 57.3 ms to 23.2 and 20.4 ms. Each test started on the upper outdoor path, walked through the authored encounter trigger and activated the Source on tic 117. The activation window peaked at 71.7 and 34.3 ms in the updated runs. The first combat segment measured 12.6 and 15.8 ms at the 99th percentile. A separate 640.2 ms frame occurred on the approach at tic 101 in one updated run. The same location stayed below 33.3 ms in the other updated run. These segment measurements exclude the journey from player spawn. Separate visual comparisons covered the approach, the boss, the player start and two views of the lower lava island.

A recorded solo run crosses the three sinking platforms, fights across the lower lava island and reaches the western ramp. Four local teleport effects start together there. The engine read about 624 KB from the package on the same frame. The six additive sprites now use exact 320 x 320 crops of the teleport artwork, adding about 194 KiB to the package. Two alternating pairs of fresh processes replayed the same movement, aim, shots and weapon changes from the same outdoor save. The longest frame in the six tics around the teleport changed from 41.3 and 43.1 ms to 17.8 and 16.4 ms. All six decoded sprites matched the source atlas pixel for pixel. The comparison also checked rendered images on the ramp. Isolated long frames at other locations still require investigation. This replay ends on the ramp before the Source encounter.

The Source trigger changes music on the same tic that it activates the boss. The engine can stream the original Ogg track directly when its ZIP entry is stored. The additional ZIP compression previously required unpacking the full track on the gameplay frame. In two pairs of fresh processes walking into the native trigger, the activation window peaked at 40.0 and 33.6 ms before the packaging change and 31.5 and 17.8 ms after it. On the trigger tic itself the maximum fell from 40.0 and 33.6 ms to 18.9 and 17.7 ms. The revised package grew by about 25 KiB. The Ogg data and all other runtime input checksums matched. The test starts on the upper outdoor approach, walks into the fight, and keeps audio and dynamic lighting enabled.

The full outdoor route is now connected through eleven authored gameplay segments with ordinary saves at their boundaries. From the last checkpoint, two normal-speed runs reached the live Source encounter and recorded additional combat. They also showed a repeatable first sight of the portal near tic 5735. The source PNG is preserved with the artwork and the runtime material uses the exact same decoded pixels in a stored TGA. In four fresh processes with identical positions, health and kill counts, the maximum around the first portal view was 66.9 and 50.8 ms before the change and 39.9 and 46.6 ms with the revised package. The reload around the preceding crest still took about 1.2 seconds. Walking into that crest from an earlier save stayed below 24 ms in two runs. A single uninterrupted performance acceptance pass remains open.
