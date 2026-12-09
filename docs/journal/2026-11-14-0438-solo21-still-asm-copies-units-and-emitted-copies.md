# 2026-11-14: solo21, the still-asm game copies: whose file each is, and four already emitted

**The list:** functions under asm/text with an asm file still in the tree, a `Game/` unit and no row in config/matched:
211, of which 31 are `eh_unwind_` funclets of drafts (they go with their parents) and 180 are the subject here. The older
list (sq2/unwritten.txt) also had the seven `eh_handler_` rows at 83c1e0-83dba0, which are now linked as funclets of
their matched parents.

**How each file was found:** for every matched function, its source's object says whether it's a definition (COMDAT
selection "no duplicates", or a static) or an inline copy (selection "any"). A slot between two definitions of one file
is that file's; a slot between the last definition of one file and the first of the next is the next file's, as cl
puts an object's copies ahead of its own functions, and 2,264 of the matched copies in such gaps are the next file's to
43 the previous one's (those 43 being vtable-made destructors and constructors; none of these slots is referenced, so
none is a virtual) ([symptom](../symptoms/2026-11-14-0438-a-copy-between-two-files-is-the-second-files.md)). Then every
object in build/src was searched for an unplaced function with the slot's bytes, relocations masked.

**Done:**
- Accepted from objects that already emit them, with no source change: 4636f0
  `CTaskSimpleCarSetPedInAsDriver::SetIsWarpingPedIntoCar` (script.cpp, the first of the six objects that emit it, in
  script.cpp's run), 61c2d0 `CEventObjectCollision::GetNormal` (TaskAttack.cpp, the only emitter, in its run) and 6c8df0
  `CMatrix::GetRwMatrix` (Planes.cpp, at the head of its run; Bmx.obj emits it too, but Bmx.cpp's run has no copy, so
  the original Bmx.cpp didn't).
- config/functions.csv: 99 units corrected, listed in the PR. 91 are copies by the rule above; 84f9a0-84fa40 are
  NetworkPC.cpp's and 84e110 ModelIndices.cpp's header-constant initialisers
  ([symptom](../symptoms/2026-11-14-0438-a-header-constant-set-between-two-sets-is-the-file-between.md)); 856c90 is the
  C runtime's (the destructor `std::_Nomemory` (8212ed) hands `atexit` for its static `bad_alloc`, at unk_c9abec, then
  the section's end padding).
- Two slots stay as they are because the file they'd go to has no unit of its own: 452f90 (pedpath.cpp's head) and
  45b0d0 (replay.cpp's run). Their neighbours carry pathfind.cpp's and Physical.cpp's units too.

**Can't be produced, so later passes can skip them:**
- 62 bare `ret`/`ret N` with no references and nothing saying which function each is: 406cd0, 407140, 407340, 407350,
  4207d0, 452f90, 453df0, 4634f0, 463530, 4650e0, 49cc10, 4abc90, 4c5930, 509a10, 509a20, the sixteen at 50e290-50e3d0,
  53c4f0, 53c530, 53d480, 53d5d0, 53d5e0, 53fb40, 572b60, 572d90, 572e90, 585fe0, 589260, 58aa40, 5d80c0, 5dab90,
  5de330, 5e0190, 5f0050, 5fec80, 609700, 609f70, 60b640, 6193e0, 6c4640, 6d0a00, 6d56a0, 70f9a0, 71d7a0, 72f390,
  72f3a0, 73b290, 742a80. Camera.obj's unplaced `~CIdleCam` is a `ret` and fits any of 509a10, 509a20, 50e2b0 or
  50e3d0; Game.obj's `std::_Destroy<CTask const*>` fits 53c4f0 or 53c530 (and std copies are left alone).
- 856c90: library code.
- 850dd0-850e70: a full set of the six header constants after Ped.cpp's set and before PedAttractor.cpp's, with no
  file's code between the two in `.text` (5e9540-5e9640 are PedAttractor.cpp's head copies): a file with no code.
- 84d330 (`MIN_HORIZONTAL_ACCEL` alone, .bss b6badc, after AEWMADecoder.cpp's `_wmvcoreLoaded` and before
  AEWeaponAudioEntity.cpp's set): AEWMADecoder.cpp's, AEWaterCannonAudioEntity.cpp's or AEWaveDecoder.cpp's; nothing
  narrows it, so its unit stays.
- 84f9a0-84fa40 and 84e110 need NetworkPC.cpp to include Camera.h and handlingMgr.h, and ModelIndices.cpp Camera.h.
  Android's files include neither (AEMP3BankLoader.cpp has such an include for the same reason), so they're left for
  the maintainer to decide.

**Next:** the remaining accessor-shaped copies (about 100), each now under the file that emits it, need a use of the
inline that file's source doesn't make yet, where Android's text has one.
