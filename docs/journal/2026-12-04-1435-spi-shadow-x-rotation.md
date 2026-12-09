# 2026-12-04: shadows and lights land on objects rotated about X (GTA_FIXES, from SilentPatch, spI, #5007)

**Done.** SilentPatch's "shadows and lights now cast correctly on map objects rotated along the X axis" (SilentPatch for
GTA SA, MIT, by Silent, used with his permission), rewritten as plain source under `GTA_FIXES` in
`CShadows::CastShadowEntityXY` (Shadows.cpp).

**Cause, in our source.** `CastShadowEntityXY` projects a shadow (or a light's patch, the additive shadows that light
the ground) onto a map object's collision triangles. It brings the shadow's corners into the object's space with the
matrix's right and forward x and y, cuts them against each triangle, then takes the cut polygon's points back to the
world by the same four numbers, `x * right.x + y * forward.x + pos.x` and so on, and adds the object's height to z
unturned. That inverse holds only for an object turned about Z alone: on one rotated about X or Y (a ramp, a tilted
roof, a slanted bridge deck) the up vector and the right and forward vectors' z are left out, so the polygon lands
beside the surface it was cut against, or above or under it.

**The change.** Under `#if defined(GTA_FIXES)`: each point goes back through the entity's whole matrix
(`pEntity->GetMatrix() * pToList[C]`), as SilentPatch does by replacing the transform with `CMatrix * CVector`. On an
object turned about Z only the result is the same.

**Next.** The other shadow items of #5007's Visuals list.
