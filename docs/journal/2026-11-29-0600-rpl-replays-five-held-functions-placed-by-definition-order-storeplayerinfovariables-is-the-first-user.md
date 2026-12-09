# 2026-11-29: #3750 (rpl) replay.cpp's five held functions placed by definition order: StorePlayerInfoVariables is the first user

**Asked (maintainer):** replay.cpp's 5 own functions out of place, about 10 KB of LINK 7's image (cen11's row 1).
Our build held RestorePlayerInfoVariables, RestoreStuffFromMem, FinishPlayback, PlayBackThisFrameInterpolation and
FastForwardToTime to the end, after PlayReplayFromHD. own18 and wp3 found no order of StorePlayerInfoVariables alone
that fixed them, and wp3's lead was a missing earlier user of the implicit `CPlayerInfo::operator=`.

## The cause

Black boxes on the real cl 13 (`/O2 /Gy /GX /MT /J`, no `.pch`; scratch `rpl/t/gen.py`, `gen2.py`), with `PD` standing
for CPlayerPedData and `PI` for CPlayerInfo, which holds one, so `PI`'s implicit operator= needs `PD`'s:

- With one first user U of `PI=`: `PD=` is written at U's slot among the functions that need nothing (pass 1), and `PI=`
  at U's slot again among the held functions (pass 2). U waits a round more. A later user R that is held anyway (here
  by a forward call) comes out right after `PI=` in pass 2, in place (test g: `f0 PD= f2 f3 z | h1 PI= h2 h3 R h4 | U`).
- If U is R itself, R comes out a round after `PI=` (test a, and main's replay.obj), and every function that calls it
  waits too.
- A separate first user of `PD=` alone writes `PI=` in pass 1 at `PI=`'s first user (test l), so it can't give the
  original's layout, where `PI=` (45def0) is among the held functions.

The original has `PD=` at 45c4b0, between IsVehiclePoolConversionValid and StorePlayerClothes (pass 1), and `PI=` at
45def0, between IsThisVehicleUsedInRecording and RestorePlayerInfoVariables (pass 2: everything from
StorePedUpdatePacket on waits for the CPool templates). So its first user is defined after IsThisVehicleUsedInRecording
and ahead of StorePlayerClothes, and isn't RestorePlayerInfoVariables. StorePlayerInfoVariables is the only other user.
Held, it comes out at 45f020, after InitialiseVehiclePoolConversionTable, so the functions after it in the original
(FinishPlayback, StoreStuffInMem, InitialisePoolConversionTables, PlayBackThisFrameInterpolation, TriggerPlayback,
FastForwardToTime, PlayReplayFromHD, PlayBackThisFrame, Update) wait at least as long. Four of them get there by
being defined ahead of a callee: TriggerPlayback ahead of StoreStuffInMem, FinishPlayback ahead of
RestoreStuffFromMem, InitialisePoolConversionTables ahead of the two conversion tables; StoreStuffInMem calls the held
StorePlayerInfoVariables. The rest already waited (PlayBackThisFrameInterpolation is defined last).

CColPoint's implicit constructor comes out ahead of `PD=` now (its first user is ProcessLookAroundCam, defined ahead of
StorePlayerClothes). LINK keeps an earlier object's copy (4217b0), so replay's is dropped and costs no byte.

## Done

replay.cpp only, definitions moved, no code changed:
- StorePlayerInfoVariables, StorePlayerClothes and RestorePlayerClothes right after IsThisVehicleUsedInRecording, in
  that order, ahead of FindSizeOfPacket. DealWithNewPedPacket calls RestorePlayerClothes first, so it gets a
  declaration at the top of the file, with a comment.
- After EmptyReplayBuffer: TriggerPlayback, FinishPlayback, StoreStuffInMem, InitialisePoolConversionTables, then
  RestoreStuffFromMem and the two conversion tables; FastForwardToTime, PlayReplayFromHD, PlayBackThisFrame, Update,
  and PlayBackThisFrameInterpolation last as before.
- Comments say that the original's layout places them (libGTASA has no replay.cpp) and why. Untagged, under the
  user's ruling on definition order fitted to the original's layout.

## Numbers

| main 57c29bc18 → this branch | own out of place | copies out of order (seq2) | LINK 7 image, bytes differ (patched) |
|-|-|-|-|
| measured | 9 → **4** (4 → 3 objects) | 200 → 199 | 63,687 → **53,677** (62,150 → 52,132) |

`.text` in place 0x41d917 → 0x41ff9a (98.74% → 98.97%); `.rdata`, `.data`, `.bss` unchanged. replay.obj's own
functions: 0 out of place. Same bytes: the build matches, try-func `--all` 0 failed. replay.cpp has no count-fragile
function and no header changed.

`.bss`: bssdump 0 of 473 objects differ from main's. check-relocation: 0 bytes differ with no pointer to explain them.

Gates: see the pull request. Kit: scratch `rpl/` (ev.py reorders replay.cpp's definitions by short name and prints the
unit's order; ro.py, u.sh; unit.py and seq.py from wp3, measure.sh/gates.sh/seq2.py/imgattr.py from cpo5), backed up
in ~/.cache/gtasa-maintainer/rpl/.
