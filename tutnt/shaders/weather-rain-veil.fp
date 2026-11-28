vec4 ProcessTexel()
{
    vec2 uv = vTexCoord.st;
    vec2 drift = vec2(sin(uv.y * 7.0 + timer * 0.45),
                      sin(uv.x * 9.0 - timer * 0.35));
    vec2 centered = (uv - 0.5) * 2.0;
    centered.y += 0.08 * drift.y;
    float envelope = 1.0 - smoothstep(0.08, 0.98, dot(centered, centered));

    // The broad silhouette carries the mist. Smoke detail only modulates its density.
    vec2 sampleUV = 0.18 + uv * 0.64 + drift * 0.014;
    float smoke = getTexel(sampleUV).r;
    float density = mix(0.30, 0.84, smoothstep(0.02, 0.72, smoke));
    return vec4(vec3(0.5), envelope * density);
}
