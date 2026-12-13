// Flow up the sprite, leaving the foot of the flame anchored.
vec4 ProcessTexel()
{
    vec2 uv = vTexCoord.st;
    float rise = 1.0 - uv.y;
    float phase = dot(pixelpos.xz, vec2(0.041, 0.053));
    float flow = uv.y * 10.0 + timer * 8.5 + phase;
    float curl = sin(flow) + 0.48 * sin(flow * 1.73 + uv.x * 6.0);
    float flicker = sin(uv.x * 15.0 + uv.y * 19.0 + timer * 13.0 - phase);
#ifdef GROUND_FIRE
    float strength = smoothstep(0.04, 0.85, rise);
#else
    float strength = 0.25 + 0.45 * rise;
#endif
    uv.x += 0.055 * strength * curl * (4.0 * uv.x * (1.0 - uv.x));
    uv.y += 0.035 * strength * flicker * (4.0 * uv.y * (1.0 - uv.y));

    vec4 fire = getTexel(uv);
#ifdef SHADED_FLAME
    // Shaded sprites already use source luminance as opacity.
    fire.a *= 0.95 + 0.05 * flicker;
#else
    // Mask dark pixels and limit the hot core before alpha compositing.
    float heat = dot(fire.rgb, vec3(0.42, 0.48, 0.10));
    fire.a *= smoothstep(0.055, 0.52, heat);
    heat = clamp(heat + 0.055 * flicker - 0.09 * rise, 0.0, 1.0);
    fire.rgb = mix(vec3(0.85, 0.13, 0.015), vec3(1.0, 0.49, 0.045), smoothstep(0.18, 0.68, heat));
    fire.rgb = mix(fire.rgb, vec3(1.0, 0.89, 0.42), smoothstep(0.65, 1.0, heat));
#endif
    return fire;
}
