# 2026-11-14: CMaths::Min/Max switched to the original's if/else (solo38)

**Done:** Maths.h now has CMaths::Min and Max as `if (v1 < v2) return v1; else return v2;` (Max with `>`), defined
after the class with Sqrt, RecipSqrt(n, d), Abs, Clamp and Eq, where the original's DWARF has their definitions
(#2426, #2396). Everything that matched still matches except three pads, and the five functions solo31 and zsrv's
minmax found broken were re-matched in the DWARF's form:
- `FlyAIPlaneInCertainDirection` (423000): Max(1.0f, step) as before (PC compares 1.0 first; Android has it the other
  way round), and the yaw and turn negated before a `*=`, as the rows at the `*=` columns show. The line between Turn's
  declaration and its `*=` has no row; `Turn = -Turn` there is chosen by the count (FAKEMATCH #2429).
- `FlyAIHeliInCertainDirection` (429a70): MoveVec a copy with z cleared and Magnitude (the DWARF's), GetMatrix for the
  heading and GetMoveSpeed for PredictedHeight (both inlined in the DWARF).
- `CAutomobile::ProcessControl` (6b1880): MAX for the wheel counts (no inlined Max on that line), and
  fSteerLimitNotSkid's Min and ASin on two lines. `ProcessEntityCollision` (6ace70): Android's DotProduct order.
- `CalculateWavesForCoordinate` (6e6ef0): the shading's MAX (no inlined Max in the function).
- `CTrain::ProcessControl` (6f86a0): DerailSpeed and BendyLimit as function statics, the bend test's DotProduct, and
  FAKEMATCH #2323's three reference locals gone.
- `PlayLoadedDialogue` (4e6f60) matches with the seven inlines after the class, unchanged.
Also: the #2396 locals in UpdatePercentages, ProcessLineSegment and both of GenerateHeli's (t by a `+=` line, z by the
Max inside SetTranslate's arguments) are gone; CEntity::PreRender and UpdateAreaDodgyness use Android's MIN; the Timer
draft is accepted (and loses its `(float)`, from solo40's column lead). The sweep compared every function's
CMaths::Min/Max with the DWARF's inlined calls and fixed HandlePlayerBreath, DrawTriangleForMouseRecruitPed,
CHeli::ProcessFlyingCarStuff, CWeaponEffects::Render and CBike::ProcessControl's spellings; UpdateRadioVolumes is
tagged (#2433).

**Learned:** docs/symptoms/2026-11-14-0925-*, -0926-* and -0927-*. The DWARF's inlined-call lines and the rows'
columns settle most ternary-era forms: a macro where no Min/Max is inlined, a statement split where the calls sit on
two lines. try-func.py refuses `--all` and every accept while the last build doesn't match, so with pads flipped the
gates have to run against a build of main (the code outside the pads is the same).

**Decided:** pads not touched (the classifier refused even a temporary retune to accept the Timer; the accept was done
against a matching build of main instead). FindNextNodeWandering (451b70) stays recorded dual although its VC10 side
now differs: it should become equivalent, which needs make-patch on a matching build.

**Next:** retune the three pads, then `try-func.py src/Game/Control/pathfind.cpp 451b70 --equivalent` and
`make-patch.py`. The drafts CastShadowEntityXY (229 to 2547 bytes) and GenerateOneRandomCar (3882 to 5732) got worse;
5f1fa0 went from 2265 to 411.
