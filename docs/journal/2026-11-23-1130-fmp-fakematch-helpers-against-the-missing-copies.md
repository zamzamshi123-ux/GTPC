# 2026-11-23: fmp, the FAKEMATCH helpers the missing copies rule out

**Job:** the open FAKEMATCH issues lnk5 and unc commented on today (#2781, #2970, #2968, #2834, #1985, #3258, #2892,
#3901): now that each helper is ruled out as a function (the original has no copy of it), the form the original had,
with evidence, landed only where it keeps the bytes and adds no other invented form.

## Notes as I go

- *KeyFramesInBlock (#3258), CAnimBlendHierarchy::MoveMemory (4cf800).* unc found `GetAnimSequence(0)->IsFlagSet(...)`
  matches on PC but left it, as libGTASA's DWARF has no GetAnimSequence inlined at 338. That absence isn't evidence:
  compiled by r15c (line-diff.py `--keep`), Android's `m_pSequences[0].IsFlagSet(SEQ_KEYFRAMES_IN_BLOCK)` and
  `GetAnimSequence(0)->IsFlagSet(SEQ_KEYFRAMES_IN_BLOCK)` give the same object: the same code, the same line table and
  the same DWARF byte for byte once the paths are masked. GetAnimSequence(0) is `&m_pSequences[0]`, whose only
  instruction is the load line 335 already made, so clang leaves no inlined scope for it. The accessor is the one
  the function's own loops use (Android's text and the DWARF's 348). So it's an (U) form: libGTASA can't tell it
  from Android's, and cl rejects Android's (57 bytes, the block delta hoisted out of the copy loop).
- Taking the bare declaration `bool KeyFramesInBlock();` out of AnimBlendSequence.h costs every unit that reads it one
  symbol (hd50, 2026-11-18-1806), and AnimBlendSequence.h is reached by every count-fragile unit: alone it breaks
  4e6f60 (8 bytes) and ConstructStatLine (3). The DWARF's anonymous enum (AnimBlendSequence.h:13, the ABS_FLAG_*
  names, which our header had as defines to save the symbols) in place of the defines overshoots: 51a740 (4) and
  5f8180 (9).
- count-windows.py on main f1934ded3 (shifts -8..+8): shift 0 is the only one that keeps every fragile function
  (Stats 55a780 0, +1 or +3..+5; Camera 51a740 -8..0; PedGroup 5f8180 -1..+4; police scanner 4e6f60 0..+7). So the
  removal needs exactly one new backed name at AnimBlendSequence.h's place in the precompiled header. The enum is about
  +6. Android's `#include "../Collision/CompressedFloat.h"` in AnimBlendSequence.h costs nothing (already included), and
  so does Android's `class CAnimBlendAssocGroup;` in AnimManager.h (already declared). Every function and member that
  libGTASA's DWARF and Android's text give AnimBlendSequence.h, AnimBlendHierarchy.h, AnimBlendKeyFrame.h,
  AnimBlendAssocGroup.h, AnimManager.h, CompressedFloat.h and CutsceneMgr.h is already in ours, and so is every one
  for the precompiled headers ahead of them (Timer, Clock, FileMgr, Draw, TxdStore, Streaming), except mobile-only
  ones: CTxdStore's texture-database statics and SetTxd, and CFileMgr's ReadBytes/Read_old. Not landed. The edit,
  ready for when a +1 turns up:
  - AnimBlendHierarchy.cpp: drop the KeyFramesInBlock body and its tag, and test
    `GetAnimSequence(0)->IsFlagSet(ABS_FLAG_DOESNT_OWN_KEYMEM)`. try-func matches with the unit alone.
  - AnimBlendSequence.h: drop the declaration and its tag.
- *const CMatrix::GetRight (#3901).* There are 6 sites, not dozens: Automobile.cpp's ProcessHarvester (2),
  Vehicle.cpp's IsOnItsSide, TaskCarUtils.cpp's ComputeTargetHeading area and GetNearestCarDoor, and
  TaskCollisionResponse.cpp's ComputeMoveDir and KillPedWithCar. At each one, libGTASA has the const GetMatrix
  inlined, or (KillPedWithCar) a `const CMatrix &mat` local in the DWARF. So libGTASA calls the const GetRight, and its
  body folds into the loads, so no record shows it. GetRight is written to through the non-const one (pickups.cpp,
  carctrl.cpp, replay.cpp), so PC's header had both. Android's own TaskCollisionResponse.cpp reads
  `m_pVehicle->m_pMat->GetRight()` elsewhere, but here that would contradict libGTASA's GetMatrix record. Nothing
  backed, so left alone.
- *GetID (#3901).* libGTASA's CAEDataStream declares `int GetID();` with m_ID private (dwarf-headers AEDataStream.h),
  the same as ours. Nothing new on how PC's decoders read m_ID.
- *CPlaceable::GetRight* (41cc70, by value, branching on m_pMat) is the original's only other GetRight copy. Its branch
  rules it out at the six const sites, whose bytes don't branch.
- *The rest of the list* (#2781 ScaleAllForced, #2970 KeepIt, #2968, #2834 H, #1985, #2892): I re-read each against
  the new rules and found nothing new. #2892's walk has no RenderWare macro beyond RwRasterGetParentMacro, which is the
  plain member read the issue already tried. #2968's case is still the stale-header one unc described, and it can't
  be written in one tree without a switch.

## Learned

- [11-23-1130](../symptoms/2026-11-23-1130-an-accessor-whose-only-instruction-clang-reuses-leaves-no-inlined-record-so-its-absence-doesnt-rule-the-call-out.md):
  a missing inlined record doesn't rule out an accessor whose only instruction clang reuses. Diff the two forms' r15c
  objects before calling such a call contradicted.
- An include of a header that's already included, and a forward declaration of a class that's already declared, cost
  no symbol, so they can't pay for anything.

## Next

- #3258's MoveMemory: one backed new name at AnimBlendSequence.h's place in the precompiled header (or a change
  elsewhere that frees one there), and then the edit above lands and KeyFramesInBlock is gone.
- The tags that rejected an accessor because a record was missing (#3473's garages.cpp GetState at 867, for example)
  are worth the r15c object diff.
