# 2026-11-10: CHeli::SearchLightCone as a draft

**Done:** `CHeli::SearchLightCone` (6c58e0, #277) from Android's source, as a NONMATCHING draft 35 bytes off, the same
size as the original. PC's differences: the corona is registered at `position` itself (Android's is 15 towards the
camera, and PC doesn't compute that point), the cone's alpha reads `CCustomBuildingDNPipeline`'s balance, and the
corner vertices are an `if` chain (cl drops the stores to 0 and 1, as nothing reads them, and keeps the compares).
`MAX(dot, 0.0f)` is `if (dot < 0.0f) dot = 0.0f` here, and the distance test before the ground light is an early
return (in docs/symptoms). The draft's float constants have alias rows.

**Left:** the scheduling of the loop's vertex positions: the original loads `posTop.x` and subtracts `position.x` for
`stripVec` between its stores of the top vertex's x and y; cl stores all six first. Moving `alphaTop` or `stripVec` ahead of
`RwIm3DVertexSetPos` didn't change it.

**Next:** try the vertex as a pointer local, or the two `RwIm3DVertexSetPos` written as member stores.
