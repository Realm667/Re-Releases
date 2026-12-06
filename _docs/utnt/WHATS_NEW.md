# UTNT Reforged — What's New

**Updated: 5 December 2026.** Current implemented features and improvements; unfinished local work is listed separately. Technical details and validation are available through the links.

## Interface, accessibility and presentation

- Scripted music continues through player resurrection. TNTLE opens with a softer music mix.
- **Cinematic title intro:** music-timed illustration dissolves and slow camera travel behind a glowing fortress border, subtle embers, a staged logo and sequential, evenly spaced localized project, author and engine credits near the bottom, a zoom-only finale with its beam aligned to the logo ampersand, ultrawide coverage, a localized “Forged in Fire” map title and clean menu transitions; reduced effects preserve a still composition. [Details](UTNT_TITLEMAP.md)

- **Sharper interface fonts:** Classic BIGFONT and Retro SMALLFONT at double resolution, with consistent letter proportions and matching localized glyphs while preserving original colors, text sizes and layouts. [Details](UTNT_HIRES_FONTS.md)
- **Basalt fortress borders:** the selected stone-and-bronze frame with amber runes replaces both border variants, preserving their transparent opening and brighter alternate presentation. [Details](UTNT_BORDER_ARTWORK.md)
- **Cyberdemon ambush ending:** a continuous cliff panorama shows the Marine with a smoking plasma rifle and fallen aliens, with the Cyberdemon and incoming rocket in the left half; both characters follow the original sprite designs. The TNTLE ending fills the viewport through the entire pan, including both endpoints on widescreen displays. [Details](UTNT_PFUB_ENDING.md)
- **Ending panorama:** a fractured planet and starfield form one continuous image across both scrolling halves. [Details](UTNT_END_PANORAMA.md)
- **Borderless title artwork:** five refreshed title and Source illustrations follow the approved original-faithful style, preserving their scenes with detailed materials and no decorative side frames. [Details](UTNT_TITLE_ARTWORK.md)
- **Scene brightness:** separate local shadow, midtone and highlight controls with instant preview, an extended adjustment range and stronger default shadow/midtone lift, preserving authored map lighting and HUD colors. [Details](UTNT_TONAL_FILTER.md)
- **Status bar and HUD:** customizable statistics, remaining counts, time, complete ammo/weapon displays, smooth health/armor values, translucent and floating layouts, matching screen borders and ability cards in the fullscreen HUD. [Details](UTNT_STATUSBAR.md), [Refinements](UTNT_TESTER_FEEDBACK.md)
- **Boss displays:** original portraits, names, health bars and percentages, plus clear shielded/vulnerable indicators for The Source. [Details](UTNT_BOSS_HUD.md)
- **Mission objectives:** 21 goals with brief summaries, hold-to-read descriptions, completion notices with a dedicated achievement jingle and saved progress. [Details](UTNT_OBJECTIVES.md)
- **Notifications and pickups:** prioritized, deduplicated hints; secret-discovery counters; actual health, armor and ammo gains; weapon, key and power-up cards, with actual key icons in lock-denial messages and an arcade coin panel for the Mario secret. [Refinements](UTNT_TESTER_FEEDBACK.md), [Notices](UTNT_NOTICES.md), [Pickups](UTNT_USABILITY.md)
- **Readable layouts:** shared UI scaling, responsive text wrapping and coordinated placement of objectives, pickups, abilities, boss bars and subtitles. [Layout](UTNT_UI_REFINEMENT.md), [HUD](UTNT_HUD_STACKING.md)
- **Automap and navigation:** coordinated colors, map information, statistics and key legend; discovered lock markers and light/sound cues at selected newly opened passages. [Automap](UTNT_EXPLORATION_UI.md), [Access cues](UTNT_USABILITY.md)
- **Reforged menu artwork:** pixel-art Quake lettering, amber rune bands and a central seal, with vertically centered skull seals and softly fading amber glow; title with clean alpha edges and transparent selectors at native and double resolution. [Details](UTNT_MENU_LOGO.md)
- **Menus and class selection:** illustrated class cards, organized Reforged options in both native menus with restored ability/environment controls, three visual presets, bronze-and-parchment colors with gold selection, a matching menu cursor, darker backgrounds, consistent BIGFONT text with concise episode translations and no build label in HUD options; consistent Reforged branding in the window title, options and credits. [Details](UTNT_USABILITY.md), [Refinements](UTNT_TESTER_FEEDBACK.md)
- **Chapter reader:** self-paced pages with larger body text across chapter and intro dialogs, opaque chapter illustrations in a two-thirds text / one-third image layout, matching bronze frames, a staged sharp-to-soft background reveal, smooth image crossfades, original voice recordings, saved reading progress and independent cooperative reading; shared, skippable TNT04A intro. [Chapters](UTNT_INTERMISSION.md), [Intro](UTNT_INTRO_CHAPTER.md)
- **Stained-glass chapters:** all sixteen chapter illustrations and two dedicated TNT04A intro portraits recreated in the approved dark, weathered glass style, with full rectangular artwork and matching proportions; the intro moves from the TNT04CN exterior, with natural volcanic terrain and soft lava haze, to the ritual chamber. [Details](UTNT_STAINED_GLASS.md)
- **Unified transitions:** narration, artwork and saved chapter/campaign results; distinct solo plaques and cooperative comparisons, including combat, weapon and ability use, collected health/armor, tied leaders and team readiness; black fades keep gameplay overlays hidden. [Details](UTNT_INTERMISSION.md)
- **Cinematic credits:** compact animated bronze cards, Remaster contributor credits, an AI-assistance acknowledgement and personal dedications, smoother pacing, camera transitions and an uninterrupted final flight. [Details](UTNT_CREDITS.md)
- **Ending atmosphere:** “Ash & Ember” color treatment, grain and stable depth of field; storm sky, glowing crater fracture and an amber lightning-and-spark finale. [Credits](UTNT_CREDITS.md), [Sky](UTNT_ENDMAP_SKY.md)
- **Four languages:** complete English, German, Spanish and French text, with matching glyphs added to the original fonts. [Details](LOCALIZATION.md)
- **Voiceovers:** louder remaster dialogue and chapter narration with protected peaks, plus optional original UTNT voice acting. [Details](UTNT_VOICE_AUDIO.md)
- **Subtitles and comfort:** scalable subtitles with optional speaker labels/background and balanced vertical padding; separate controls for injury overlays, heartbeat, smoke, heat and motion effects. [Details](UTNT_UI_REFINEMENT.md)

## Abilities and gameplay feel

- **Flamethrower:** sustained fire preserves the detail in the original flame sprites, with orange trails that fade and a softer glow at the point of impact. The Afrit's fire wave and the Alien Queen's sweeping breath also retain their orange flame detail where sprites overlap.
- **Weapon switching:** all twelve weapons holster and draw at 15 units per tic, up from six.
- **Secondary weapon fire:** rapid Chaingun fire with 50% higher sustained cadence and double spread, balanced pistol bursts, vertical Shotgun spread, defensive Flamethrower pressure blasts with refraction, piercing PyroCannon fireballs with afterburn and smoky explosions, single-barrel Super Shotgun, bouncing rocket-launcher grenades with a dedicated tumbling voxel, impact-responsive spin, muzzle smoke and a subtle smoke trail, heavy homing plasma and chained BFG shots that navigate nearby obstacles, with alternating single-barrel flashes, smoother heavy-plasma cadence, shared ammo, saved state, class-ability support, selective projectile glow, HUD mode badges and localized first-pickup hints. [Details](UTNT_SECONDARY_FIRE.md)

- **Soul Harvester and Hell's Fury:** overlapping homing skulls, trails and impact particles retain their gold shading.
- **Terror:** a warm orange flicker lights nearby surfaces and fades with the death animation.
- **HellWarrior:** varied shield duration and red blood. [Details](UTNT_TESTER_EFFECTS.md)
- **TNT03B spider brood:** surviving little spiders die with the last large spider, including late hatchlings. [Details](UTNT_TESTER_EFFECTS.md)

- **Movement tilt:** smooth, adjustable sideways camera inclination with fixed HUD and comfort controls; reduced effects disable it. [Details](UTNT_RELEASE_EFFECTS.md)
- **Alternate enemy deaths:** reference animations for nine enemy families and their stealth variants, preserving combat behavior, resurrection and boss completion; Flamer/Pyrocannon kills gradually char with fading amber cinders. [Fire deaths](UTNT_TESTER_EFFECTS.md) [Details](UTNT_RELEASE_EFFECTS.md)
- **Six class abilities:** Commando — Overdrive (firing speed) and Bollwerk (protection); Marine — Rage (damage) and Regeneration (healing); Scout — Weak Spot (critical hits) and Cloak (invisibility). [Details](UTNT_ABILITIES.md)
- **Ability feedback:** remappable controls, duration/cooldown cards, distinct screen effects and activation/expiry sounds. [Details](UTNT_ABILITIES.md)
- **Smoother recoil:** camera recoil reduced by 75% and interpolated, including BFG charging. [Details](UTNT_RECOIL.md)
- **Surface footsteps:** distance-based terrain sounds with adjustable volume. [Implementation](../../tutnt/zscript/UTNT_Classes.zc)

## Effects and environment

- **TNT03A2 lava cavern:** directly editable map scenery, stone-framed translucent fog windows and closed lava-fall models, clearer distance haze, brighter platform tops, finer organic wall and ceiling formations with blended joins and larger rock textures, irregular cliff edges, corner ribs and shoreline rocks, fissures with continuous entrance haze and darker, denser cavern skyboxes, player-relative parallax and matching texture scale, a framed lava fall, soft lava haze without clipped bands, drifting smoke, suspended dust and occasional ceiling grit with spatial sound; original routes and encounters preserved. [Details](UTNT_CAVERN.md)

- **Voxel pickups and decorations:** selected Cheello models, including all three keycards, the shell box, explosive barrel and its explosion frames, and original-lowres UTNT objects use the active PLAYPAL at native pixel scale, with correctly scaled previews, individual wall-aware map facing, requested stationary or rotating presentation, preserved actor behavior, working card/skull inventory and locks, and a localized Cheello credit in the ending. Sam & Max props retain their sprites. [Details](UTNT_VOXELS.md)

- **Selective brightmaps:** compatible masks from the four TNT releases plus native-pixel enemy eyes, fire attacks and explosions, seed/heart details including the heart voxel, selective barrel nukage glow without self-light, and selected lamps, runes, circuits and switch states; selectively glowing TNT01 glass and ceilings that visibly switch off; shared images preserve existing CRT materials and avoid duplicate bindings, with the custom spider explosion sequence restored. [Details](UTNT_BRIGHTMAPS.md)

- **Deadwood decorations:** three tree and three stump sprite designs in the selected weathered, deeply charred and heavily snow-covered gray families replace existing decorations throughout the campaign, including type-47 stumps, using native PLAYPAL colors and preserved approved pixel artwork, with charred wood in TNT02, stable variation, preserved map placements and collision, dry props in the dusty TNT03A2 cave, save/load support and matching sky-room lighting. [Details](UTNT_DEADWOOD.md)

- **Light rays:** soft spatial downlights and directed grille rays preserve their original size. TNT02's lava corridor uses half-opacity wall rays throughout. The rays retain gentle movement, light-dependent transparent dust, softened geometry boundaries, coordinated illumination and smooth detail transitions across existing map actors. [Details](UTNT_LIGHT_RAYS.md)

- **Sparse grass:** eight randomly varied, nonblocking tufts on grass floors outside the Super Mario secret, with ground-matched pixel colors, soft roots, distance fading and stable save/load placement. [Details](UTNT_GRASS.md)

- **Candelabra lighting:** amber dynamic light for the custom candelabra in TNT03B and TNT04A. [Implementation](../../tutnt/GLDEFS.txt)
- **Selective glow:** adjustable, color-matched projectile and explosion halos with smooth fadeout. [Details](UTNT_EFFECT_GLOW.md)
- **Organic fire:** animated flame fragments, embers, smoke and matching light for orange, green and blue torches, burning barrels and floor fires; continuously flowing and crossfading fire-window materials. [Materials](UTNT_TESTER_EFFECTS.md) [Details](UTNT_FIRE_EFFECTS.md)
- **Combat and teleport effects:** directed sparks, impact dust, electrical pulses and returning teleport fragments; corrected BFG ring sizes and restored rocket trails with smooth fading, rotation and expansion, native-size Archvile fire with sparse smoke, lighter and varied projectile trails, clearer Bruiser smoke, longer-lived impact/generator sparks, damaging spore clouds, SoulHarvester brightmaps without self-light and amber hitscan lighting. [Follow-up](UTNT_TESTER_EFFECTS.md) [Refinements](UTNT_TESTER_FEEDBACK.md), [Details](UTNT_INDUSTRIAL_FX.md), [Particle sizes](UTNT_PARTICLE_SIZES.md)
- **Lost Souls:** continuous ember trails anchored behind the skull. [Implementation](../../tutnt/zscript/UTNT_Fire.zc)
- **Smoke, steam and water:** softer ambient smoke, turbulent pressure steam, improved fountains and animated impact/landing splashes. [Steam](UTNT_STEAM.md), [Water](../../tutnt/zscript/UTNT_Splash.zc)
- **Layered liquids:** flowing water, slime and blood with visible surface waves and clearer TNT01 water; depth-layered void and star fields, retaining authored map scrolling. [Details](UTNT_LIQUIDS.md)
- **Lava:** glowing depth, crust and cooled rafts following authored floor scrolling; rounded spill edges in TNT02/TNTLE, restored original-size lava embers and improved emissive visibility through fog. [Lava](UTNT_LAVA.md), [Embers](UTNT_PARTICLE_SIZES.md), [Edges](UTNT_LAVA_LIPS.md), [Fog](ENVIRONMENT_FOG_GUIDES.md)
- **Portals and teleporters:** unified amber energy, original runes, rotating seals, depth effects, proximity distortion and particle suction from both sides, with wall-occluded particles, restored TNT01 and TNT02 rune spawners and smaller floor seals framed in rusty steel. [Refinements](UTNT_TESTER_EFFECTS.md) [Details](UTNT_RITUALS.md)
- **Dynamic weather:** escalating rain/snow cycles, gusts, splashes, snow veils and responsive ambience, with shelter and skybox coverage, softer snow veils and feathered ground mist in heavy rain, stronger storm thunder and reduced distant-rain rendering cost. [Refinements](UTNT_TESTER_EFFECTS.md) [Details](UTNT_WEATHER.md)
- **Weather on the visor:** refracting rain droplets and trails, accumulating frost and gradual clearing under shelter. [Details](UTNT_WEATHER_VISOR.md)
- **Wet surfaces:** rain gathers and dries in irregular patches. Wet TNT02 floors reflect the courtyard sky and lava with a lightweight material shader. The environment menu adjusts reflection strength from 0–300% on both the shader and optional live mirrors. The default doubles the original reflection weight. [Details](ENVIRONMENT_EFFECTS.md)
- **Distance Blur:** optional global distance-based softening with adjustable intensity, a stepped start-distance slider, denser geometry/actor distance reconstruction with shorter searches in enclosed views, and HUD weapon protection. [Details](UTNT_DISTANCE_BLUR.md)
- **Underwater atmosphere:** liquid-specific tint and restrained distance-dependent blur for clearer visibility, alongside separately adjustable distortion. [Details](ENVIRONMENT_EFFECTS.md)
- **Footprints:** fading snow and wet sole marks, including moving-floor support. [Details](ENVIRONMENT_EFFECTS.md)
- **Moving mechanisms:** dust along rubbing edges, improved smoke clearance/fading, and distance-attenuated camera shake scaled to connected moving surfaces. [Details](ENVIRONMENT_CONTACT_DUST.md)
- **Heat shimmer:** repaired original heat effects plus localized lava distortion, amber haze and glow across nine maps, including visible lava walls and 3D floors. [Heat](UTNT_HEAT_FIX.md), [Environment](ENVIRONMENT_EFFECTS.md)

- **Voxel display option:** default-on voxel models can be switched to original sprites during play, including brightmapped barrels and hearts, with saved local preferences. [Details](UTNT_VOXELS.md)

- **Pickup and switch feedback:** smoothly pulsing green/blue armor and key lighting for sprites and voxels, bonus lights without self-illumination, and native switch feedback preserved on wet surfaces. [Details](UTNT_TESTER_FEEDBACK.md)

- **TNT01 machine failure:** the yellow skull releases a directional shockwave and arcing showers of sparks as all three machines explode. Broken monitors shower falling sparks. [Details](UTNT_TESTER_EFFECTS.md)
- **TNT02 corridor fixes:** a DoomTrooper can move freely beside a recessed wall, and the amber fog thins into the rock passage without visible vertical bands. A stray metal panel beneath the lava-pit walkway has been removed.
- **Readable signs:** the TNT02 armory sign fades out on another Use press and can be reopened immediately. [Details](UTNT_TESTER_EFFECTS.md)

## Skies and materials

- **TNT01:** animated blood-red storm, fixed mountain ridges and red haze; original gameplay geometry restored. The weapon pickup at (2048, 2240) grants the Flamer. [Sky](UTNT_STORM.md), [Terrain restoration](UTNT_TNT01_LANDSCAPE.md)
- **TNT02:** dark thunderclouds, distant mountains, coordinated outdoor lighting and distance-dependent lightning/thunder with fewer first-flash stalls. [Details](UTNT_THUNDER.md)
- **Cursed Peak (TNT03A1/TNT03A2):** shared winter panorama, moving clouds, southern sunset, day/night transitions, snowfall-responsive haze and distant flakes that retain their shape in sustained wind. [Details](UTNT_CURSED_SKY.md)
- **TNT03B/TNT04A:** layered volcanic caldera, glowing valleys, ash clouds and rotating storm eye; distant burning comets in TNT04A. [Caldera](UTNT_CALDERA.md), [Comets](UTNT_WAR_SKY.md)
- The lava curtains around the TNT04CN rift islands gradually fade into the dark abyss. The three sinking rock platforms play the Plat1 movement sequence when stepped on.
- **TNT04B:** ash-dark outer sky with layered basalt mountains, embers and comets; a separate animated inferno around the floating islands, with towering fire, distant cliffs, a magma abyss, softly fading island mist and a skybox with ambient occlusion disabled, rising cinders and flickering firelight with a consistent warm ambient tint throughout the fire-sky exterior. Three cave lamps cast a soft cool-white light on the nearby rock. Both bridge railings block movement while letting projectiles through. The twin cascades near the bridge, the northern cave fall and both barred lava recesses use the animated vertical lava material. Each recess casts orange light through its grate. Four recessed floor panels now have rusted metal grates. The red fire behind the furnace grille crossfades between its three original frames. [Ash sky](UTNT_ASH_SKY.md), [Inferno](UTNT_INFERNO_SKY.md)
- **TNT04CN:** beam-aligned cloud opening, orbiting floating rocks, depth parallax and distant comets. [Details](UTNT_RIFT_SKY.md)
- **TNT04C:** restrained lava-lit clouds and floating scenery, corrected colors/lighting and platform placement, preserving the original height-dependent sky views. [Details](UTNT_ALTERNATE_SKY.md)
- **TNTLE:** basalt cavern with flowing lava falls and a separate ember-night sky; corrected filtering seams. The saucer above the Queen arena has dark, rust-pitted armor plates and recessed vents. Four red light grilles surround the central emitter, each with a single centered row of six complete illuminated panels. [Details](UTNT_TNTLE_SKY.md)
- **Expanded textures:** 37 active material expansions, blended snow-tile boundaries and aligned large rock surfaces reduce repetition while preserving original scale and selected original materials; TNT04B bindings remain active after its map geometry update. [Details](UTNT_AREA_TEXTURES.md)
- **Natural terrain edges:** raised rock skylines, rounded snow cornices with softer shading, smoothly blended rock ledges, pronounced soil ledges, gravel caps and feathered grass/wall-foot transitions; includes upper-texture boundaries, height-map detail and sector ceiling glow. [Details](UTNT_SKY_EDGES.md)
- **Surface relief:** normal maps and parallax across rock, ground, grass, snow, ice, masonry, metal, rust, wood, crates and technical surfaces; source-traced doors, crates, shelves, vents and technical panels, refined snow and masonry, additional slotted floors, slab joints, wood variants, profiled panels, riveted plates and coordinated door families with corrected QDOOR9 contours, further square tile floors with rounded corners or recessed scratches, supports and coordinated wall trims, aligned wall/floor relief and restrained material sheen. [Details](UTNT_ORGANIC_MATERIALS.md)
- **TNT02 Mario secret CRT:** local curved-screen treatment with scanlines, RGB phosphor mask and soft glow; the normal map and HUD remain clear. [Details](UTNT_MARIO_CRT.md)
- **CRT monitors:** stronger convex glass relief, dedicated fullbright display maps, corrected Q2COMP14 glass alignment, scanlines, threshold-controlled phosphor glow and RGB color fringes, with enhanced soft view-dependent live room reflections with bounded capture frequency and separate comfort/performance controls; camera-feed textures are excluded. [Details](UTNT_CRT.md)
- **Palette consistency:** restored global PLAYPAL support, corrected blue PNG assets and coordinated plasma projectile, trail, impact, glow and lighting colors. [Details](UTNT_PALETTE.md)

## Boss encounters, stability and tools

- **Smaller game package:** shared duplicate images and generated models, lossless PNG recompression and model-number compaction, plus removal of obsolete water atlases, with preserved resource references and pixel/geometry regression checks. [Details](ASSET_OPTIMIZATION.md), [PNG optimization](PNG_OPTIMIZATION.md)

- **Editor loading:** bounded generated terrain-class files eliminate long UDB parsing stalls while preserving model definitions; internal surface/terrain material aliases stay out of texture browsing, and generated texture tables restore modular material previews when loading the source folder. [Details](DEFINITION_LAYOUT.md)

- **The Source in both endings:** shared runic shield, opening seal, exposed heart, impact/Guardian feedback and attack cues; a broad orange-gold plasma helix with flowing hot currents, shared by both arenas and their skybox beams, and a synchronized black-hole implosion with smoke, refraction, lighting, sound and final fade. [Details](UTNT_SOURCE.md)
- **Quieter map starts:** texture-alignment counters appear only when explicitly requested for diagnostics.
- **Engine modernization:** enforced UZDoom 5.0.3 minimum, native save-loading corrections and optional render-time diagnostics in the UTNT menu, saved presentation states, local cosmetic simulation, current shader APIs, explicit numeric conversions and revised motion blur/postprocessing. [Engine baseline](PERFORMANCE_MULTIPLAYER.md#uzdoom-503-baseline-2026-11-07), [Refinements](UTNT_TESTER_FEEDBACK.md) [Implementation](../../tutnt/zscript/UTNT_Presentation.zc)
- **Performance and multiplayer:** quality controls, local cosmetic actors and random streams, shared effect caches, bounded legacy projectile trails, lighter blood spray on low or reduced effects, and smoothly graded smoke, blood, spark and ember density with adjustable detail distances, staggered terrain checks, bounded gore cleanup, client-only spatial weather/heat queries, idle objective queues, map-load model precaching, reduced canvas uploads and shader work, with eight-player and save/load regression coverage. [Details](PERFORMANCE_MULTIPLAYER.md), [Source](UTNT_SOURCE.md)
- **Campaign and cooperative fixes:** corrected scripts/maps, shared checkpoints, safer simultaneous respawns, portal handling and cutscene recovery; complete eight-player campaign starts, with local spawn, hub-travel and multiplayer regression coverage. [Campaign](../../tools/test_campaign.py), [Coop](UTNT_COOP.md)
- **Build and validation:** reproducible snapshot builds, lossless model compression, ACS compilation, automatic map-material validation after map or UZDoom build changes, and engine checks; regression tools for gameplay, save/load, UI, effects, translations and fonts, organized definition modules with validated entrypoints and duplicate-include rejection, synchronized generated manifests and stable heat-table line endings, per-tic bridge frame traces with fixed and shifted camera controls, and a walkable gallery of all 332 relief variants. [Build](README.md), [Production sources](PRODUCTION_SOURCES.md), [Definition layout](DEFINITION_LAYOUT.md), [Material gallery](UTNT_ORGANIC_MATERIALS.md)

## Local work awaiting completion or commit

- **Texture remasters:** artwork at twice the original dimensions, with individual tombstone frames and lettering, UTNT monster and rune glass, repaired fluorescent tubes and in-world computer diagrams; 51 revised assets checked, earlier transparent assets still awaiting alpha correction. [Details](UTNT_HIRES_TEXTURES.md)

- **High-resolution artwork:** 34 title, chapter, frame and ending replacements at twice the image dimensions; locally staged with documented resource checks. The selected steel armory warning sign uses stencil lettering and replaces the embedded screenshot with a no-entry notice. [Artwork](../../tools/artwork/interms-hires/README.md), [Armory sign](UTNT_HIRES_TEXTURES.md#tnt2schl-warning-sign-alternatives)
- **Pending integration:** further Lost Soul/fire, palette, map, lava-spill, heat and boss-HUD corrections remain uncommitted; their completion status is not established here.

The experimental TNT01 terrain remodels, underwater caustics and extra scenic lighting were withdrawn and are excluded from the current feature set.

The remaining tester reports, including translucent ray ordering, unreproduced boss rectangles, the existing snow-sky test discrepancy and editor/runtime verification limits, are tracked in [Tester effects follow-up](UTNT_TESTER_EFFECTS.md).

## Maintenance

Keep this list in English and update it with each relevant feature, improvement, fix or reversal before committing. Use one short entry per distinct feature, merge refinements into the current description, and leave tuning values, implementation history and test details in the linked documents. Keep the date and pending-work status current; do not list concepts as completed features.
