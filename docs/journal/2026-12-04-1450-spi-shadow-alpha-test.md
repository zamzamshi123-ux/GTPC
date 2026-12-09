# 2026-12-04: the light under fires and pickups shows (GTA_FIXES, from SilentPatch, spI, #5007)

**Done.** SilentPatch's "static shadows not rendering under fire and pickups" and "light shadows from fire now show up
properly" (its static and stored shadow alpha test fixes; SilentPatch for GTA SA, MIT, by Silent, used with his
permission), rewritten as plain source under `GTA_FIXES` in `RenderScene` (Main.cpp).

**Cause, in our source.** `CShadows::RenderStaticShadows` and `RenderStoredShadows` set the alpha test's reference to 0
but leave its function as it is, `rwALPHATESTFUNCTIONGREATER`, so a pixel is drawn only if its alpha is over 0. The
light patches are additive shadows (`SHAD_TYPE_ADDITIVE`, blended one to one), which carry their light in the vertex
colour: `CFireManager`'s glow under a fire (Fire.cpp) and `CPickups`' glow under a pickup (pickups.cpp) are stored with
a brightness of 0, and the brightness is the vertices' alpha. Every pixel of them failed the test, so the coloured glow
on the ground under fires and pickups never showed on PC.

**The change.** Under `#if defined(GTA_FIXES)`, `RenderScene` sets the alpha test function to
`rwALPHATESTFUNCTIONALWAYS` around the two calls and puts the previous one back after them, as SilentPatch's wrappers
do. The dark shadows blend by their alpha, which a pixel of alpha 0 leaves unchanged, so they look the same.

**Next.** The other shadow items of #5007's Visuals list.
