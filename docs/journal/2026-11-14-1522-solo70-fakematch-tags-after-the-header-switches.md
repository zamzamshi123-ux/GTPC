# solo70: FAKEMATCH tags retried after the Min/Max and CVector header switches

**Done.** Today's two header switches, `CMaths::Min/Max` as the original's if/else (#2435) and CVector's form A with
`MagnitudeSqr` after the class (#2465, #2473), changed the IL nodes and symbol numbers that count and bracket
workarounds were tuned to. I retried the untagged form (Android's text or the DWARF's) of the tags in functions that use
`CMaths::Min/Max`, `MIN/MAX`, `Magnitude`, `MagnitudeSqr`, `DotProduct` or CVector's compound operators, on 7e5415f38,
with `try-func.py`, and swept the count where the tag is a count of unused locals.

**Removed: #2433** (`CAERadioTrackManager::UpdateRadioVolumes`, 4ea010). The two `MIN`s weren't standing in for
anything: PC's first clamp calls `GetEffectsMasterScalingFactor` and `GetMusicMasterScalingFactor` twice, which an
inline function can't do (libGTASA calls them once, so mobile's text really is `CMaths::Min`). At the second, cl leaves
`CMaths::Min` out of line (weighted 86 against inlT 74), and with it inlined (`/d2inlT90`) the bytes are the macro's.
docs/symptoms/2026-11-14-1522-* has it.

**Unchanged by the switches.** Each is as many bytes off as its issue says, or needs the same count:

| Tag | Function | Untagged |
|---|---|---|
| #2345 | CBike::ProcessControl (6b9250) | still 7 unused ints (none: 1376 bytes); bSkipPhysics at the DWARF's line (the top) 1141-2542 bytes with 0-9 |
| #2443 | CBike::ProcessControl, vecOrigMoveSpeed on one line | 5 ints 1405 bytes, 6 20, 7 7, 8 matches: the split statement counts as one of the eight |
| #2371 | CPlane::PreRender (6c94a0) | still 10 or 18 ints; without the bracket 8 bytes at 10 and 18 |
| #1153 | CPhysical::ApplyCollision(CEntity *) (5435c0) | still only 3 (4 bytes at +29 otherwise) |
| #2351 | ProcessCommands1200To1299 (48b590) | still 9 or more (375 bytes otherwise) |
| #2104 | PickNextNodeToFollowPath (427740) | 11, 12 and 15 match; 0-10 986 bytes |
| #2429 | FlyAIPlaneInCertainDirection (423000) | `float Turn = -OrientationDiff;` and a blank line: 13 bytes |
| #2437 | CPed::ProcessEntityCollision (5e2530) | Android's two divisions: 4 bytes, with Android's Sqrt for mag2d too |
| #2340 | CAESoundManager::Service (4f0000) | 5 bytes, either bracket alone too |
| #2387 | four functions | ComputeClearTarget 213, CInterestingEvents::Add 7, fxEmitter 109 (28 with `prtPtr->m_pos -` straight), DrawContollerScreenExtraText 58 |
| #2397 | three functions | CCoronas::Render 10, ParseToken 10, AimGun 276 (222 with CMaths::Min/Max) |
| #1766 | nine functions | GeneratePedCreationCoors 2, Process_Editor 477, Process_DW_PlaneCam2 53, both World.cpp DiCo pairs 9, LookForChatPartners 440, ProcessBoatControl 30, AddSingleWheelParticles 241, DoBulletImpact 6 |
| #2011 | SetupSuspensionLines, DoDoomAiming | 4, 20 |
| #1985 | CAutomobile::ProcessSuspension | header DotProduct: 9 |
| #1855 | CCamera::ImproveNearClip | 26 |
| #454 | LiesInsideBoundingBox, IsEntityBlockingTarget | 8, 8 |
| #1164 | CWeapon::TakePhotograph | 4 |
| #2116 | CPhysical::ApplyCollision(CPhysical *) | 12 |
| #2099 | CEntity::PreRender | Android's pGeom: 7 |
| #2012 | BreakObject_c::SetBreakInfo | int32 triId: 4 |
| #2303 | CPed::PositionPedOutOfCollision | Android's block: 305 |
| #2149 | TestCollisionBetween2MovingRects | initialised at its declaration: 123 |
| #2251 | MakeTyresMuddySectorList | GetBaseVehicleType(): 4 |
| #1525 | CStencilShadows__ListEntities | without the pragma: 557 |

So the PRs that made the switches had already re-tuned what they moved (#2345's count is 7 under form A), and none of
the other tags' reasons went with them. #2104's comment says 11 or 13 to 17; 12 matches now too.

**Not looked at:** pads, Camera.cpp's pinned functions, the RenderWare files (their compound operators are RwV3d's, which
didn't change), Ropes.cpp and the drafts solo65 and solo68 hold, GenerateOneRandomCar.
