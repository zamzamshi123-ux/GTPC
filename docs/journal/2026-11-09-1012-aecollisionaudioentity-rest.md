# 2026-11-09: AECollisionAudioEntity.cpp's other functions (#115, and four of #114's list)

**Done:** ten functions match, all from Android's source: the six #115 had left (ReportCollision,
ReportObjectDestruction, ReportWaterSplash(CPhysical *, ...), PlayOneShotCollisionSound, PlayLoopingCollisionSound,
UpdateLoopingCollisionSound) and four that functions.csv files under AEAudioUtility.cpp (#114) but which are this
class's: InitialisePostLoading (4da050), ReportGlassCollisionEvent (4da070), ReportWaterSplash(CVector, float) (4da190)
and Service (4da2c0). ReportGlassCollisionEvent has to be defined in this file, as ReportObjectDestruction inlines it
twice.

**Learned:** PC's source differs from Android's in small ways the asm shows, each tried once: `PlayDelayMs > 0`
(`jbe`), the switch's glass case after the wood ones, the vehicle splash's frequency before its time, the speed test as
`SurfaceA == CAR && SurfaceB != PED`, `fRelSpeed` set to 0 in an `else`, `(A * B) / 10000.0f` grouping, `Log10(...) * 20
+ volume` in PlayLooping only, PlayOneShot's slot set at the loop's top and before the bank checks, `MIN(100, ...)`
with a short cast, `>= 100`, `- 3.0f`, early `return`/`continue` for the `<=` tests (`jnp`), `DotProduct(up, normal)`,
BMX tested with `!=`, and models 342, 364, 343 in that order. PC's model index names are `miBballCol`,
`miPunchbagnu` and `miImyBbox`. The loop alignment finding is in symptoms/ under the same time.

Also matched: sub_4da030 (#114's list), `CEntity::GetIsPhysical`'s out-of-line copy, which this file emits as
ReportCollision calls it rather than inlining it.

**Left:** sub_4DBE50, nullsub_264 and the constructor at 507550 (#115's list), not looked at.
