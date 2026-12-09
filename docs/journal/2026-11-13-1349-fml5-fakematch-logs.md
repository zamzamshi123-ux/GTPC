# fml5: FAKEMATCH tags read through the logging compiler (middle of fmlogB)

Went through the middle of fmlogB.tsv (between fml2's top and fml4's bottom), skipping issues another contributor filed
in the last day, pads, statics and tools, and Camera.cpp's count-fragile spots. Each tagged form was logged with and
without its workaround (`logging-cl.py ... /d2Fg`).

| issue | function | what the log shows | outcome |
| --- | --- | --- | --- |
| #885 | `CPlane::VehicleDamage` 6cc4b0 | allocator: Android's two reads make one CSE range after the tests; the original loads the entity before the impulse test | untagged (a load never moves into an earlier block) |
| #942 | `IsOnScreen` 6e67a0 | frame: named matrix `refs=3`, Android's temporary `refs=2` (operator* gets eax); the original has three `lea`s | untagged |
| #908 | `CSpecialFX::AddWeaponStreak` 7233f0 | the same, three times | untagged |
| #792 | `RasterResample`/`RasterBlur` | cl 13 doesn't fold a `const float`; Android's `TEXELOFFSET` (0.0f there, 0.5f here) | untagged, Android's name |
| #1058 | three `CAEVehicleAudioEntity` functions | `merge hoisted` leaves the dead load (#2231); the BMX compare is executed (#2097); the `return;` turns the tail merge (as 424f80) | untagged |
| #868 | `CEntity::AttachToRwObject` 533ed0 | the rpATOMIC compare is executed (#2097) | untagged |
| #972 | `CPhysical::RemoveAndAdd` 542560 | allocator: Android's pOldInfoNode is one range to the end (forced into ebp); the original has two (stack and esi) | untagged |
| #1032 | `_rwD3D9LightDirectionalEnable` | VC6 never offers a callee of 175+ (this is 284) unless it's marked inline | `__inline` untagged; the loop and the sort callback stay |
| #983 | `CTaskComplexLeaveCar::CreateNextSubTask` 6419f0 | the case's position decides which copy the tail merge keeps | case order untagged; the door switch stays |
| #1164 | `CWeapon::TakePhotograph` 73c1f0 | object side: arguments go right to left (#2093); ped side: the difference temporary's z ($404) is numbered below y ($406) | object side untagged; ped side open |
| #1162 | `CVehicle::SpecialEntityCalcCollisionSteps` 6d0e90 | DotProduct's `$T` pairs ranked by number mod 8; GetMatrix() adds a number per call, which turns right(1) and up(2) | open |
| #1118 | `CRunningScript::ProcessCommands0To99` 465e60 | `[ptr+0]` ranked by the pointer's number mod 8; one more first-pool symbol before case 4 lets Android's names match | open |
| #1525 | `CStencilShadows__ListEntities` 711760 | sub_710ba0 weighted 39 (60 with HasShadowTriangles' tests written out), needs 74 | open |
| #837 | `D3D9RenderPreLit` 5da6a0 | NotLit weighted 77 at PreLit, 57 in the callback: no single definition in this file can do both | open (symptom of this time) |

**Learned.** Two symptoms of this time: a named object passed with `lea` has one more frame reference than a temporary,
and a callee can't be inlined at a cold site and called at a hotter one from one definition. Register ranges say how
many variables the original had as frame slots do: one value in two places (stack, then esi) is two variables.

**Helpers** (in `build/fml5/` of the worktree): `lc.sh` (logging compile with the game's flags), `syms.py` (a function's
symbol numbers from its commute lines), `notes.md` (per-issue numbers).
