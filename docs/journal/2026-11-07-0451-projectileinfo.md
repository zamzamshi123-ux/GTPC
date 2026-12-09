# 2026-11-07: CProjectileInfo from source (#329)

**Done**: 11 of Game/Weapons/ProjectileInfo.cpp's 12 own functions match, `AddProjectile` (0xbe0 bytes) among them.
`Update` (0xd40 bytes) is a draft with the same logic and calls, and its comment says what differs. Three placeholders took
Android's names from their callers: `cProjectileInfo__createExplosion` is `RemoveNotAdd` (called from
`CWeapon::FireProjectile`, as in Android), `sub_739a40` is `RemoveIfThisIsAProjectile` (from
`CPools::MakeSureSlotInObjectPoolIsEmpty`), and `CProjectileInfo__RemoveProjectile` is `RemoveProjectile`.
`sub_506ed0` is `CAudioEngine::ReportObjectDestruction` (it forwards to the collision entity, as Android's does).

**Learned**: PC's version differs from Android's in places: `Update` returns at once in replay playback, has no auto flare
for the player's car and keeps its tuning for the heat seekers fired at planes in two statics (`A` = 0.15 and `D` = 0.95,
Android's unused locals); `RemoveProjectile` and `Update` test types in if chains, `RemoveProjectile` doesn't test the
projectile for null before reporting a molotov's destruction, and `GetIsPhysical` is a range. The six 16-byte functions after
the file (739b00 to 739b50) are `CWeaponInfo` getters (flags at 0x18, the floats at 0x5c to 0x68) and a `return this`:
the next file's (ShotInfo.cpp's) inline copies, unreferenced.

**Decided**: `_miFlare` was renamed `MI_FLARE` and `CEntity__getModellingMatrix` `_ZN7CEntity11GetRwMatrixEv` across `asm/`,
as the name check needs Android's names; `GetRwMatrix` stays main's inline, and `cl` still calls its out-of-line copy in `AddProjectile`, as the original does. `Update` stays a draft
after about 15 tries: it's close, but its register allocation differs all through.

**Next**: `Update`'s loop header (the original scales `i * 9` in each address and spills `pProjInfo`), then its rocket
collision test, which the original has once with both rocket cases jumping to it.
