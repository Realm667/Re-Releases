// Included sources: 234d351e1e09e8c236c7fda288aadbdf5167f3a1f06385afb4214953997219de
#include "shaders/organic/relief.glsl"
#define ENV_ORIGINAL_BODY SetupOrganicMaterial(mat);
#define SetupMaterial OrganicEnvironment
#include "shaders/environment/surface.glsl"
#undef SetupMaterial
#undef ENV_ORIGINAL_BODY
void SkyEdgeOriginal(inout Material mat){OrganicEnvironment(mat);}
#include "shaders/skyedges/ceiling_glow.glsl"

void SetupMaterial(inout Material mat)
{
 SkyEdgeOriginal(mat);
 float up=normalize(vWorldNormal.xyz).y;
 mat.Base.rgb*=1.0+0.12*max(up,0.0)-0.48*max(-up,0.0);
 SkyEdgeCeilingGlow(mat);
}
