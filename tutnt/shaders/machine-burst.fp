// The reactor destroys TID 252 at tic 210. Negative time draws the charge-up.
void main()
{
    vec2 uv = TexCoord;
    vec2 resolution = vec2(textureSize(InputTexture, 0));
    vec2 metric = vec2(resolution.x / resolution.y, 1.0);
    vec2 radial = (uv - 0.5) * metric;
    float radius = length(radial);
    float t = (age - 210.0) / 35.0;
    float envelope = smoothstep(-1.0, -0.12, t) * (1.0 - smoothstep(0.05, 1.6, t));
    float release = smoothstep(-0.075, 0.04, t);
    float ripple = sin(20.0 * radius - 12.0 * t);
    float front = (radius - max(t, 0.0) * 1.45) / 0.115;
    float shock = release * exp(-front * front);
    vec2 shift = radial / max(radius, 0.035) / metric
        * (mix(-0.009, 0.010, release) + 0.006 * ripple + 0.030 * shock);
    shift.x += 0.006 * sin(uv.y * 24.0 - t * 13.0) / metric.x;
    float edge = min(min(uv.x, 1.0 - uv.x), min(uv.y, 1.0 - uv.y));
    shift *= strength * envelope * smoothstep(0.0, 0.025, edge);

    vec2 p = uv + shift;
    vec2 halfPixel = 0.5 / resolution;
    vec3 color = texture(InputTexture, clamp(p, halfPixel, 1.0 - halfPixel)).rgb;
    color.r = texture(InputTexture, clamp(p + 0.12 * shift, halfPixel, 1.0 - halfPixel)).r;
    color.b = texture(InputTexture, clamp(p - 0.12 * shift, halfPixel, 1.0 - halfPixel)).b;
    float flash = step(0.0, t) * exp(-max(t, 0.0) * 5.0) * 0.82;
    float echo = smoothstep(0.46, 0.52, t) * exp(-max(t - 0.52, 0.0) * 6.0) * 0.24;
    color = mix(color, vec3(1.0), vec3(1.0, 0.72, 0.37) * (flash + echo) * strength * envelope);
    FragColor = vec4(color, 1.0);
}
