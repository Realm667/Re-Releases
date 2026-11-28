// Scene-only optical displacement from the yellow skull's direction in view space.
void main()
{
    vec2 uv = TexCoord;
    vec2 local = (uv - viewRect.xy) / viewRect.zw;
    vec2 centered = local - 0.5;
    vec2 flow = centered * blastAxis.z - blastAxis.xy;

    // Perspective expansion in front, contraction behind, translation at the side.
    // The near edge receives a sideways hit first. The pulse then crosses the view.
    float travel = clamp(0.30 * length(flow) - 0.28 * dot(centered, blastAxis.xy), 0.0, 0.46);
    float t = phase - arrival - travel;
    float hit = smoothstep(-0.025, 0.045, t) * exp(-max(t - 0.045, 0.0) * 6.8);
    float recoil = smoothstep(0.13, 0.31, t) * (1.0 - smoothstep(0.33, 1.55, t));
    float charge = smoothstep(-1.0, -0.12, phase) * (1.0 - smoothstep(-0.12, 0.04, phase));
    float kick = (0.32 * hit - 0.115 * recoil - 0.075 * charge) * strength
               * (1.0 - smoothstep(1.14, 1.6, phase));

    vec2 edge = min(local, 1.0 - local);
    vec2 shift = kick * flow / max(1.0, length(flow));
    float margin = max(0.085, 2.0 * max(abs(shift.x), abs(shift.y)));
    float border = smoothstep(0.0, margin, min(edge.x, edge.y));
    vec2 shifted = uv - viewRect.zw * shift * border;
    FragColor = texture(InputTexture, shifted);
}
