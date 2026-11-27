# UTNT documentation

Current feature and maintenance documentation is collected here. Commands and inline source paths are relative to the repository root unless explicitly stated otherwise.

## Remaster overview

- [UTNT Remaster â€” What's New](WHATS_NEW.md): compact, continuously maintained English overview of implemented features, improvements and ongoing local integration.
- For every UTNT feature, behavior change, improvement, fix or reversal, review and update this overview in the same task before committing. Keep entries brief and in English, consolidate related refinements, distinguish unfinished work, and keep the date and detail links current. Tuning values and implementation history belong in the linked detail documents. Internal changes without a relevant new outcome need no artificial entry.

## Engine requirement

UTNT Reforged requires **UZDoom 5.0.3 or later** and DOOM2.WAD. The production ZScript version directive rejects older engines with an upgrade message. All cooperative peers must use matching engine and mod builds. See [the 5.0.3 assessment and diagnostics](PERFORMANCE_MULTIPLAYER.md#uzdoom-503-baseline-2026-11-07).

## Build and checks

Run `tutnt_build.bat` from the repository root. Local configuration is in the ignored `tools/utnt-env.cmd` (`UTNT_PYTHON`, `UTNT_ACC`, `UTNT_ENGINE`, `UTNT_IWAD`). Keep the shared `tutnt.pk3` at the root; temporary packages belong under `D:/Codex/ReReleases/UTNT Reforged/.codex/builds/`. Run `python -B tools/check_work_layout.py` before finishing a task.

A changed map triggers native validation of its material and environment bindings. A changed UZDoom executable or core PK3 triggers validation of all 13 maps. The build records its successful checks in `tools/map-bindings.json`. [Map binding workflow](UTNT_AREA_TEXTURES.md#automatische-prüfung-nach-map--oder-uzdoom-updates)


## Features and maintenance

- [Asset storage optimization and audit](ASSET_OPTIMIZATION.md)
- [Localization: English, German, Spanish and French](LOCALIZATION.md)
- [Double-resolution interface fonts](UTNT_HIRES_FONTS.md)
- [Performance and multiplayer simulation](PERFORMANCE_MULTIPLAYER.md)

- [UTNT_ABILITIES.md](UTNT_ABILITIES.md)
- [Secondary weapon fire](UTNT_SECONDARY_FIRE.md)
- [UTNT_ALTERNATE_SKY.md](UTNT_ALTERNATE_SKY.md)
- [UTNT_AREA_TEXTURES.md](UTNT_AREA_TEXTURES.md)
- [UTNT_ASH_SKY.md](UTNT_ASH_SKY.md)
- [UTNT_BOSS_HUD.md](UTNT_BOSS_HUD.md)
- [Reference enemy and surface brightmaps](UTNT_BRIGHTMAPS.md)
- [Reference alternate deaths and movement tilt](UTNT_RELEASE_EFFECTS.md)
- [UTNT_CALDERA.md](UTNT_CALDERA.md)
- [UTNT_CREDITS.md](UTNT_CREDITS.md)
- [CRT monitor glass and room reflections](UTNT_CRT.md)
- [UTNT_CURSED_SKY.md](UTNT_CURSED_SKY.md)
- [TNT03A2 lava cavern](UTNT_CAVERN.md)
- [UTNT_EFFECT_GLOW.md](UTNT_EFFECT_GLOW.md)
- [UTNT_ENDMAP_SKY.md](UTNT_ENDMAP_SKY.md)
- [UTNT_EXPLORATION_UI.md](UTNT_EXPLORATION_UI.md)
- [UTNT_FIRE_EFFECTS.md](UTNT_FIRE_EFFECTS.md)
- [UTNT_HEAT_FIX.md](UTNT_HEAT_FIX.md)
- [UTNT_HUD_STACKING.md](UTNT_HUD_STACKING.md)
- [UTNT_INDUSTRIAL_FX.md](UTNT_INDUSTRIAL_FX.md)
- [UTNT_INTERMISSION.md](UTNT_INTERMISSION.md)
- [UTNT_INTRO_CHAPTER.md](UTNT_INTRO_CHAPTER.md)
- [UTNT_LAVA.md](UTNT_LAVA.md)
- [UTNT_LAVA_LIPS.md](UTNT_LAVA_LIPS.md)
- [UTNT_LIQUIDS.md](UTNT_LIQUIDS.md)
- [UTNT_NOTICES.md](UTNT_NOTICES.md)
- [UTNT_OBJECTIVES.md](UTNT_OBJECTIVES.md)
- [UTNT_ORGANIC_MATERIALS.md](UTNT_ORGANIC_MATERIALS.md)
- [UTNT_PALETTE.md](UTNT_PALETTE.md)
- [UTNT_PORTALS.md](UTNT_PORTALS.md)
- [UTNT_RECOIL.md](UTNT_RECOIL.md)
- [UTNT_RIFT_SKY.md](UTNT_RIFT_SKY.md)
- [UTNT_RITUALS.md](UTNT_RITUALS.md)
- [UTNT_ROCK_EXPANSION.md](UTNT_ROCK_EXPANSION.md)
- [UTNT_ROCK_ROLLOUT.md](UTNT_ROCK_ROLLOUT.md)
- [Natural rock and snow skyline edges](UTNT_SKY_EDGES.md)
- [UTNT_SOURCE.md](UTNT_SOURCE.md)
- [UTNT_STATUSBAR.md](UTNT_STATUSBAR.md)
- [UTNT_STEAM.md](UTNT_STEAM.md)
- [UTNT_STORM.md](UTNT_STORM.md)
- [UTNT_THUNDER.md](UTNT_THUNDER.md)
- [UTNT_TNT01_LANDSCAPE.md](UTNT_TNT01_LANDSCAPE.md)
- [UTNT_TNTLE_SKY.md](UTNT_TNTLE_SKY.md)
- [UTNT_TNTLE_SKY_FIXES.md](UTNT_TNTLE_SKY_FIXES.md)
- [UTNT_UI_REFINEMENT.md](UTNT_UI_REFINEMENT.md)
- [UTNT_USABILITY.md](UTNT_USABILITY.md)
- [UTNT_VOICE_AUDIO.md](UTNT_VOICE_AUDIO.md)
- [UTNT_WAR_SKY.md](UTNT_WAR_SKY.md)
- [UTNT_WEATHER.md](UTNT_WEATHER.md)
- [UTNT_WEATHER_VISOR.md](UTNT_WEATHER_VISOR.md)

## Historical reports and concepts

The editable local archive is `D:/Codex/ReReleases/UTNT Reforged/.codex/notes/README.md`. These fixed Git-history links remain available on GitHub:

- [TNT04B_SKY_CONCEPT.md](https://github.com/Realm667/Re-Releases/blob/aea25d019f137f47a7772a895d9f4733f62a6898/TNT04B_SKY_CONCEPT.md) â€” Approved initial concept; implementation: UTNT_ASH_SKY.md.
- [UTNT_MODERNIZATION.md](https://github.com/Realm667/Re-Releases/blob/aea25d019f137f47a7772a895d9f4733f62a6898/UTNT_MODERNIZATION.md) â€” Historical first modernization report.
- [UTNT_SECOND_PASS.md](https://github.com/Realm667/Re-Releases/blob/aea25d019f137f47a7772a895d9f4733f62a6898/UTNT_SECOND_PASS.md) â€” Dated second-pass implementation and acceptance report.
- [UTNT_PACKAGE_AUDIT.md](https://github.com/Realm667/Re-Releases/blob/aea25d019f137f47a7772a895d9f4733f62a6898/UTNT_PACKAGE_AUDIT.md) â€” Historical package-loss investigation; permanent rules are in AGENTS.md.
- [UTNT_TNT01_ORGANIC.md](https://github.com/Realm667/Re-Releases/blob/aea25d019f137f47a7772a895d9f4733f62a6898/UTNT_TNT01_ORGANIC.md) â€” Both terrain revisions withdrawn on 2026-09-11; restoration: UTNT_TNT01_LANDSCAPE.md.

Screenshots formerly tracked in `tools/validation/` link to their preserved Git revisions. Local originals remain under `D:/Codex/ReReleases/UTNT Reforged/.codex/validation/`. Runtime source files and build commands retain their existing locations.

## Definition file layout

See [Definition layout](DEFINITION_LAYOUT.md) for the nine root entrypoints, module directories, generated tables and validation commands.

- [Voxel pickups and decorations](UTNT_VOXELS.md): selected models, original-lowres sources, palette mapping, rotation and validation.

- [Editable production sources and direct ZIP rules](PRODUCTION_SOURCES.md)

## Local development workspace

New local chats start in `D:/Codex/ReReleases/UTNT Reforged`; attach the unchanged
`G:/Entwicklung/DoomDev/Projects/realm667.git` source checkout as the second folder.
Agent outputs and local dependency copies live directly below the D: project
`.codex/` directory. See [tools/LOCAL_WORK.md](../../tools/LOCAL_WORK.md).
