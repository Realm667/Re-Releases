// TNT01. Only refract the part of the world viewed across a liquid plane.
float wet(ivec2 cell)
{
    vec4 rows = cell.y < 4 ? rows0 : cell.y < 8 ? rows1 :
                cell.y < 12 ? rows2 : cell.y < 16 ? rows3 : rows4;
    return float((int(rows[cell.y % 4]) >> cell.x) & 1);
}

void main()
{
    vec4 scene = texture(InputTexture, TexCoord);
    FragColor = scene;
    vec2 uv = (TexCoord - viewRect.xy) / viewRect.zw;
    if (any(lessThan(uv, vec2(0))) || any(greaterThan(uv, vec2(1)))) return;

    vec2 p = uv * vec2(23, 18);
    ivec2 i = min(ivec2(floor(p)), ivec2(22, 17));
    vec2 f = p - vec2(i);
    float mask = mix(mix(wet(i), wet(i + ivec2(1,0)), f.x),
                     mix(wet(i + ivec2(0,1)), wet(i + ivec2(1,1)), f.x), f.y);
    // Fade inward at the shore rather than spreading waves onto nearby rocks.
    mask = smoothstep(0.52, 0.98, mask);
    if (mask <= 0.0) return;

    vec2 size = vec2(textureSize(InputTexture, 0));
    vec2 pixel = 1.0 / size;
    vec2 q = uv * vec2(size.x / size.y, 1.0);
    float t = waveTime;
    vec2 waves = vec2(sin(q.y*65.0 + q.x*11.0 + t*1.65) + 0.42*sin(q.y*121.0 - t*2.35),
                      0.65*cos(q.x*34.0 - q.y*19.0 - t*1.15) + 0.4*sin(q.y*87.0 + t*1.8));
    vec2 radius = pixel * clamp(size.y/840.0, 0.8, 2.4);
    vec2 st = clamp(TexCoord + radius*waves*1.65*mask,
                    viewRect.xy + radius*1.6, viewRect.xy + viewRect.zw - radius*1.6);
    vec2 dx = vec2(radius.x, 0.0), dy = vec2(0.0, radius.y);
    vec3 refracted = texture(InputTexture, st).rgb * 0.4
                   + (texture(InputTexture, st + dx + dy).rgb + texture(InputTexture, st - dx - dy).rgb
                    + texture(InputTexture, st + dx - dy).rgb + texture(InputTexture, st - dx + dy).rgb) * 0.15;
    FragColor.rgb = mix(scene.rgb, refracted, mask*0.85);
}
