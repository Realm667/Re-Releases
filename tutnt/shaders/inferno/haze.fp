// Local mist clings to the foot of each island wall.
float HazeHash(vec3 p) { p=fract(p*.1031);p+=dot(p,p.yzx+33.33);return fract((p.x+p.y)*p.z); }
float HazeNoise(vec3 p) {
 vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 return mix(mix(mix(HazeHash(i),HazeHash(i+vec3(1,0,0)),f.x),mix(HazeHash(i+vec3(0,1,0)),HazeHash(i+vec3(1,1,0)),f.x),f.y),mix(mix(HazeHash(i+vec3(0,0,1)),HazeHash(i+vec3(1,0,1)),f.x),mix(HazeHash(i+vec3(0,1,1)),HazeHash(i+vec3(1,1,1)),f.x),f.y),f.z);
}
void SetupMaterial(inout Material mat) {
 vec3 p=pixelpos.xyz/vec3(100.,64.,100.);p.y-=timer*.10;
 float n=.7*HazeNoise(p)+.3*HazeNoise(p*2.13+7.);
 // Each strip spans one cliff face. Feather its ends and dissipate the mist
 // before the flared bottom of the mesh can silhouette against the sky.
 float u=vTexCoord.x;
 float ends=smoothstep(0.,.20,min(u,1.-u));
 float height=pixelpos.y+(n-.5)*24.;
 float density=smoothstep(-285.,-195.,height)*(1.-smoothstep(-193.,-141.,height));
 vec3 color=mix(vec3(.32,.095,.018),vec3(.96,.35,.055),n*.8);
 mat.Base=vec4(color,.44*ends*density*smoothstep(.12,.82,n));
 mat.Normal=normalize(vWorldNormal.xyz);
}
