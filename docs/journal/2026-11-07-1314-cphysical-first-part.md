# 2026-11-07: CPhysical's first part (#6)

**Done:** 42 of the 45 CPhysical functions claimed on #6 match: the constructor and destructors, the sector lists (`Add`,
`Remove`, `RemoveAndAdd`, the moving list), the force and friction-force families, the speeds, gravity, air resistance,
`ApplyFriction()`, the collision records, the lighting, `CanPhysicalBeDamaged`, `ProcessControl`, `SkipPhysics`,
`ProcessEntityCollision`, `ApplyScriptCollision`, `PlacePhysicalRelativeToOtherPhysical`, both `AttachEntityToEntity`,
`DettachAutoAttachedEntity`, `CheckCollision`, `CheckCollision_SimpleCar` and `TestCollision`. `ApplyCollision(CEntity *,
...)`, `ApplySpringCollisionAlt` and `ApplySpringDampening` are drafts, each a few bytes of x87 order off. Placeholders
named from Android's source order and callers are listed in the pull request. `_miKPoolballcue` is `MI_POOL_CUE_BALL` now.

**Learned:** PC's CPhysical is an older Android: no range test in `Add`, no `default` in the type switches, the pool-ball
and bike constants as `static`s, and `ApplyFriction()` calling `CVector::MagnitudeSqr` and `operator*=` out of line. Three
findings went to symptoms: calls in a sum follow the declaration order, a `static const float` keeps `powf`'s argument a
float, and `CEntryInfoNode::Add` clears `m_pPrevious`.

**Decided:** `TimeCycle.h` declares `GetAmbientGreen_BeforeBrightness` first (#973) and `RemoveAndAdd` walks a copy of
its iterator (#972), both FAKEMATCHes. `CTaskSimpleClimb` got a padded layout up to `m_nHeightForPos`, beside #947's
declaration of the same class.

**Next:** the rest of #6 (the inline copies at its edges, `ApplySpeed`, `ApplyFriction` with a colpoint, the collision
and shift sector lists, `PositionAttachedEntity`, `DettachEntityFromEntity`, `ProcessCollision`, `ProcessShift`) is free.
