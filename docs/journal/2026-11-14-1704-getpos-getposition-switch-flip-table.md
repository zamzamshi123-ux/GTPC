# getpos: CPlaceable::GetPosition as the original's if/return after the class, and what it flips

**Not landed.** With `GetPosition()` in the original's shape every matched function but one matches again, most of
them by going back to Android's text. `CTrain::ProcessControl` (6f86a0) is the one that doesn't, so `Placeable.h` keeps
the ternary for now. The whole package is on branch `game-getposition-switch-wip-zsrv` (one commit on 5c261e719).
`try-func.py --all` there fails only 6f86a0, plus `CPlane::ProcessControl` (6c9260), which matches when it's run alone,
so it's a knock-on of the train.

## The shape

The DWARF and the rows give `if (m_pMat) return m_pMat->GetTranslate(); return m_transform.GetTranslate();`, with no
`else`, defined after the class (docs/symptoms/2026-11-14-1704-*). The r15c candidates are in
`build/getpos/clang/` of the `.wt/getpos` worktree. On the cl side, the `else` form and the form with all of the
class's inlines after it (as the DWARF has them) were both measured with `try-func.py --all`, and both did worse.

## Flip table (try-func --all against main 5c261e719)

The if/return form breaks 24 matched functions for real. Another 10 fail in `--all` only as knock-ons, through the
cross-function symbol check, and match alone. Each of the 24 was probed with `int ddN = 0; ddN++;` lines at the top
of the body (`build/getpos/probe.py`; `PF='int dd{k} = 0;'` gives the plain valued form), then fixed as follows:

| Function | Off | Probe | Fix on the WIP branch |
|---|---|---|---|
| 41cfb0 GetCarToGoToCoorsStraightLine, 41d0e0 ...Accurate, 41d210 ...Racing | 10/2/2 | +3 | Android's direct `return CMaths::Sqrt(...)`; the DWARF has no locals, so `fDistance` was a workaround |
| 422620 FindPercDependingOnDistToLink | 10 | - | Android's text (no DistSqr/Perc): FAKEMATCH #1328's half goes |
| 42f3c0 GetAIHeliToAttackPlayer | 4 | +3, +7 | Android's text (the DWARF's locals) needs 3 more valued ones: still #1328, now three unused ints |
| 42a630 SteerAIHeliTowardsTargetCoors | 13 | any but 4k | the text is the DWARF's and Android's; one unused int (new tag) |
| 427740 PickNextNodeToFollowPath | reloc | dd++ +1/+2 | #2104's 15 ints and `nUnused0++;` (no plain count from 0 to 21 does it) |
| 4335e0 SteerAICarWithPhysicsTryingToBlockTarget | 2 | +1 | Android's SqrDistToTarget |
| 4336d0 SteerAICarTowardsPointInEscort | 8 | +1 | Android's CarToTarget |
| 454340 CPhoneInfo::Update | 2 | any but 4k | Android's `NewVal = ...; bIsRinging = NewVal & 1; if (bIsRinging)` at the second ringing site (+ its declarations) |
| 455720 CPickups::DoPickUpEffects | 8 | +1, +4 | Android's bShine; bDoLightEffect (the DWARF's constant `true`) still left out: with both it's 8 bytes |
| 513be0 Process_Cam_TwoPlayer_Separate_Cars_TopDown | 2 | +1 | Android's `const float MINHEIGHT = 30.0f;` |
| 535fa0 CEntity::PreRender | 7 | - | Android's `RpGeometry *pGeom`: FAKEMATCH #2099 goes |
| 53f9a0 CPad::StartShake_Distance | 14 | any | Android's (the DWARF's) `float Distance = 0.0f;` |
| 53fa70 CPad::StartShake_Train | 8 | 1-7 | PC only; one unused int (new tag) |
| 5a1980 CObject::DeleteAllTempObjectsInArea | 7 | +1 | Android's DistSqr |
| 5e65a0 CPed::PreRenderAfterTest | 2 | +1 | Android's bVisibleForCamera |
| 5f0360 CPed::KillPedWithCar | 4 | +1, +2 | Android's bAffectsPed (the DWARF's) isn't enough in its block; one unused int at the top (new tag) |
| 5f1b00 CanPedJumpObstacle(ped, entity) | 6 | none | Android's `const CVector &vDir = ...GetForward()`: FAKEMATCH #1684 goes |
| 645910 ComputeRouteToDoor | 6 | none | `DotProduct(normals[door_side], m_vTarget)`, Android's argument order |
| 6ae0d0 MakeTyresMuddySectorList | 2 | +1 | Android's GetBaseVehicleType(): FAKEMATCH #2251 goes |
| 6c7050 CHeli::ProcessControl | 1478 | dd++ +5/+6 | no plain count (1-8, top or in the search-light block); Android's TargetSpeed reads and two-statement timer stores change the code. Five incremented unused ints (new tag) |
| 6f86a0 CTrain::ProcessControl | 19 | none | **open**: the end's `(OldPosition - GetPosition()).Magnitude()` sums in the other order; no count from 1 to 16, plain or incremented, matches (the size jumps by a byte at most of them) |
| 7002d0 CPointLights::RenderFogEffect | 2 | any but 4k | one unused int (new tag); PC's text is older than Android's |
| 707b40 StoreShadowForPedObject | 2 | - | FAKEMATCH #831's three ints go |
| 71afc0 FindWindowSectorList | 8 | - | FAKEMATCH #1270's three ints go |
| 71fa40 IsPointBehindOccluder | 4 | +3 | Android's one-line `DotProduct(FaceNormals[Face], ...) - FaceOffset[Face]`, as the rows (944, 945) show |
| 7295e0 CWaterCannon::PushPeds | 4 | any but 4k | one unused int (new tag); Android's vWaterSpeed/vWaterPos references and chained Min/Max change the code |

6946a0 (#1790) didn't flip: it matches with its seven dead locals and without them, so the tag goes too. The draft
`CCam::Process_AttachedCam` (512b10) matches under the switch.

Knock-ons, which match alone: 42d0e0, 483bd0, 54ba60, 54cff0, 54dfb0, 567750, 62fd00, 6a32b0, 6b4410, 6beb20 and
6c9260. They all report `SwitchVehicleToRealPhysics goes to 423fc0, and to 463a4b from another function` or something
like it, and they clear once the real flips match.

## What blocks landing

Only `CTrain::ProcessControl`. solo38 (#2435) already found that its end magnitude's order depends on the function's
statics and DotProduct form. Another statement-level search like that one, under the switch, is the next step. When it
matches, the WIP branch can land as it is, with a FAKEMATCH issue opened for its six new count tags (42a630, 53fa70,
5f0360, 6c7050, 7002d0, 7295e0; written `#NNNN` on the branch). It closes #831, #1270, #1790, #2099, #1684 and #2251,
and narrows #1328 to 42f3c0.
