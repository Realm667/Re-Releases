// Included sources: bd8f68e8a2703c0171256cce8a41f053d9575e1fb6fc8e4285b9b89b7d8762c0
#include "shaders/organic/relief.glsl"
#define ENV_ORIGINAL_BODY SetupOrganicMaterial(mat);
#define SetupMaterial OrganicEnvironment
#include "shaders/environment/surface.glsl"
#undef SetupMaterial
#undef ENV_ORIGINAL_BODY
void SkyEdgeOriginal(inout Material mat){OrganicEnvironment(mat);}
#include "shaders/skyedges/ceiling_glow.glsl"

float SkyEdgeBlendValue(int i) { return (SkyGlowNumber(texelFetch(skyEdgeBlend,ivec2(i,0),0).rgb)-8388608.0)/256.0; }
void SetupMaterial(inout Material mat)
{
 SkyEdgeOriginal(mat);
 float up=normalize(vWorldNormal.xyz).y;
 mat.Base.rgb*=1.0;
 SkyEdgeCeilingGlow(mat);
 vec2 n=vec2(SkyEdgeBlendValue(0),SkyEdgeBlendValue(1))/4096.0;
 float d=dot(pixelpos.xz,n)-SkyEdgeBlendValue(2);
 float lo=SkyEdgeBlendValue(3),hi=SkyEdgeBlendValue(4),fade=SkyEdgeBlendValue(5);
 mat.Base.a*=smoothstep(lo,lo+fade,d)*(1.0-smoothstep(hi-fade,hi,d));
}
