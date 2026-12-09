# 2026-11-09: EventHandler.cpp part three, the big responses

**Done:** issue #88's untried responses, from Android's source with the PC changes the asm shows. Matching:
`ComputeKnockOffBikeResponse` (4b9ff0), `ComputeDraggedOutCarResponse` (4bcc30), `ComputePedCollisionWithPedResponse`
(4bdb80), `ComputePedCollisionWithPlayerResponse` (4be7d0, one FAKEMATCH, #1233), `ComputeBuildingCollisionResponse`
(4bf2b0), `ComputePersonalityResponseToDamage` (4bf9b0), `ComputeDamageResponse` (4c0170), `ComputePedThreatResponse`
(4c19a0), and `CTaskComplexSeekEntity<CEntitySeekPosCalculator>::SetTargetRadius`'s out-of-line copy (4bc470).
`ComputeVehiclePotentialCollisionResponse` (4c0bd0) is a draft.

**Learned:**
- PC's source differs from Android's in small ways that the asm shows plainly: `== true` on bool calls is gone (cl
  emits `cmp al, 1` for it), the knock-off-bike response starts its event pointer at NULL, the ped-player response sets
  `bPedShouldAvoidOtherPed` once (group 0 with three members or more) and reads it where Android tests `sameGang`, the
  building response passes `bIsHeadOnCollision` to the walk-round task where Android passes true/false, the damage
  response calls `HasKilledPed()` alone, tests gas weapons spray can first and writes the weapon test as
  `< WEAPONTYPE_LAST_WEAPONTYPE`, and the duck-forever length is 0xe0ff/0x967f as in #1096.
- A `switch` whose `TASK_NONE` case is laid out right after the jump table has that case first in the source
  (personality and threat responses).
- An `if (x == NULL) {...} else {...}` in place of `if (x) {...} else {...}` changed which `new` blocks cl tail-merged in
  the building response, and the whole function matched with it.
- `ComputeDamageResponse`'s killed branch is laid out last though its die task is unwind state 0: cl moved it there by
  itself, from Android's order.
- Header declarations flipped 4c27d4 again (symptom file extended); the count is what matters.

**Decided:** `ComputeVehiclePotentialCollisionResponse` stays a draft after about fifteen variants: the original keeps the
min-avoid-speed branch out of line and a test of the 0.175 centre width in the scared path, and none of the forms tried
gives that layout (listed in its comment). FTASK_AIM and the speech contexts are written as numbers with the name in a
comment, as the rest of the file does, to keep headers from growing.

**Next:** 4c0bd0's layout; the unreferenced `sub_4BC4A0` (`fld [ecx+0x1c]; ret`) looks like `GetSlowDownDistance`'s
out-of-line copy of the seek task, with no caller to prove it.
