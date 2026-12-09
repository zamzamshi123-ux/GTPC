# du6: rewritten drafts in Game/N* onwards against Steam

**Done:** went back over the drafts of `config/rewritten.csv` in units `Game/N*` onwards and outside `Game` (not Audio)
with `dual.py --nonmatching --diff` and du4's instruction diff. None is dual yet.

- `CWeapon::DoBulletImpact` (73b550, `certain`): VC10's side from 1,590 bytes off to 993, and cl 13's instruction diff
  from 491 lines to 477, with three changes the compact exe agrees with: the lock-on target read first with the hit
  entity as its fallback, `pHitPed == pThisPed`, and Android's `* 180.0f / PI`
  (`docs/symptoms/2026-11-12-1259-vc10-keeps-times-180-over-pi-as-two-operations.md`). cl 13's frame, 0x10 bigger than
  the original's, is what's left there, and in VC10 an inlined CMaths::Min and the order of `fShootForce * normal`.
- `CPedGroupIntelligence::Process` (5fc4a0): the compact exe's else calls pCurrent's GetEventType first and Steam's
  pHighest's, so the two exes disagree there. Android's else-if gives VC10 the same bytes as the draft.
- `CPlane::PreRender` (6c94a0, `likely`): cl 13 is 75 instruction-diff lines off, all in the Harrier skirt block; Steam
  has the same odd x-term order in its DotProducts. Android's forms there didn't help either side.
- `FireOneInstantHitRound` (73af00) and `ChooseCivilianOccupation` (612f90): looked at again, nothing new tried that
  moved them.

**Left:** `CCarEnterExit::GetNearestCarPassengerDoor` (650bb0), claimed by zsrv's gp3a. The other drafts are hundreds of
bytes off on VC10's side in many places (604500, 614720, 62c190, 63e990, 68dc60, 68e950, 72cae0, 5f1fa0, 6513a0).

**Next:** DoBulletImpact's frame in cl 13 is the blocker. In VC10, GetLocalDirection and ApplyForce's argument order.
