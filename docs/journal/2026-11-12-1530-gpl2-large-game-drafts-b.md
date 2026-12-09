# Large game drafts, second list (gpl2)

Game drafts (cl 13) over 1500 bytes scoring 0.95-0.97 on `draft-scores.py`, plus the 0.97+ ones #2002 didn't reach,
skipping units with open PRs (carctrl, Vehicle, train, Automobile; and Camera, Physical and the rest of #2019's once it
opened) and anything claimed in the last six hours.

Matched:

- `CTaskComplexSeekEntity<CEntitySeekPosCalculatorRadiusAngleOffset>::ControlSubTask` (496760): written as script10.cpp's
  matched copy of the same template (46f800) is: the in-water test sets `pBoatStandingOn = NULL` again, and the tired
  arm's else is `CreateSubTask(TASK_FINISHED)`, whose inlined copy gives the original's ten extra unwind states. Worth
  checking for any template draft: another unit's instantiation may already match.
- `CTaskComplexKillPedOnFootArmed::CreateNextSubTask` (62c190): the flag test turned round (symptom 1530). Patched
  (rewritten.csv) with a certain Steam pair, but it matches the compact exe outright, and `dual.py` says not dual.

Smaller: `CHud::DrawCrossHairs` (58e020) reads its weapon texture as "CROSSHAIR" (866c68 holds the capitals); the code
is unchanged at 58 bytes.

No change, notes in their comments: `Process_FollowPedWithMouse` (50f970; StickAlphaOffset's statement first gives 13
instructions off from 21 but splits the keyboard arm's join), `RenderStoredShadows` (70a960; valued-local counts trade
bytes for instructions), `CWeaponEffects::Render` (742cf0). Looked at without new ideas: ProcessOneOccluder (71e5d0),
CTaskComplexKillCriminal::CreateFirstSubTask (68dc60), PositionPedOutOfCollision (5e0820), UpdateCarAI (41da30).

#2019's Magnitude() brackets don't move Process_AimWeapon, Process_FollowCar_SA or Process_FollowPed_SA.

Tooling: `ps` inside the sandbox doesn't see unsandboxed processes, so a pg2.py run moved to the background looked dead
while it was still editing Camera.cpp; check with the sandbox off before starting another run on the same file. pg2.py
finds its start marker with `str.index`, so a marker that also occurs in an earlier function searches that one instead.
Helpers: `/home/owner/.cache/gtasa-pc/helpers/gpl2/` (gpl's, pointed at this worktree, plus `probend.py`, the
valued-locals probe scored by nd.py).
