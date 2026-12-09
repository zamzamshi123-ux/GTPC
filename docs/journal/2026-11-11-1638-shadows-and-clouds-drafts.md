# Shadows and clouds drafts

Took the ten drafts left in `Shadows.cpp` (#299) and `clouds.cpp` (#226).

Matched:

- `CShadows::StoreStaticShadow` (`70ba00`): parentheses round the fade's right side,
  `ShadowStrength = (1.0f - (Dist - MaxDist * 0.75f) * (4.0f / MaxDist));`, turn cl's `fstp st(1)` into the
  original's `fxch st(1); fstp st(0)` (docs/symptoms/2026-11-11-1629-*). `StoreShadowForVehicle` still matches.
- `CClouds::RenderHorizon` (`5d8870`): the light's direction read through a `RwMatrix *` local
  (`CVector dir = pMatrix->at;`) gives the original's registers in the copy; the draft's comment had only noticed the
  prologue.

Closer:

- `StoreRealTimeShadow` (66 bytes to 7): void, as PC's never sets `al` and its one caller ignores it (header and
  RealTimeShadow.cpp's alias row changed with it), plus three parenthesised right sides from the greedy search.
- `RenderStoredShadows` (588 to 89): parentheses round V's right side in the water corner macro. The greedy search
  doesn't see inside macros: those were tried by hand.
- `CastShadowEntityXY` (2540 to 2084, 0x15 bytes short instead of 0x25): parentheses round `Points[0]`'s two sums. The
  greedy search also kept parentheses in the `INOROUT_FIRST` cases that lowered the count further (1352), but only by
  un-merging that case from `INOROUT_IN`, which the original shares, so they were dropped.
- `IsEnvirinmentMappingSupprted` (48 to 23): the three flags in a struct stop cl folding them into the tests and give the
  original's first 0x33 bytes; still a draft, and the struct is only there for that.
- `RenderBottomFromHeight` (366 to 360).

Unchanged: `StoreShadowForPole` (45), `VolumetricCloudsRender` (592), `RenderSkyPolys` (2640, not worked on: it needs
the five polys' vector arithmetic rewritten from the asm). Each draft's comment lists what was tried.

Next: `StoreRealTimeShadow`'s last 7 bytes are the order of the by-value `CVector` argument's copy; `CBirds::Render`
(`712810`, not this chunk) has the same `fxch st(1); fstp st(0)` symptom StoreStaticShadow had.
