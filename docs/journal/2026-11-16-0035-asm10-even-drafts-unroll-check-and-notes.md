# 2026-11-16: asm10, the even drafts: no unrolling, notes on 60dc50 and 745920

**Done:** went through drafts-even.txt's free drafts (all but zsrv's 7086b0, 6aab50 and 6e1a60, SalihOPP's 527fa0
and zyqvolt's audio, 4dfe30 and 4e7990), and 720640 and 436540, which have matched. Nothing matched; notes added to two drafts.

- **Unrolling:** no draft on the list unrolls a loop. rank-drafts on the 16 free drafts has every one within 33 bytes
  of the original's size (5d9900 +33 from its inlining, 45f380 +23 from ScaleAllForced, 575130 +16), and no comment in
  them mentions unrolling. The notes that do (Ropes, garages, darkel, PedGroup, Bike, Automobile, Heli, specialfx,
  CustomBuildingDN) are on matched functions or other lists. So #2732's lever has nowhere to go on this list.
- **60dc50 FindWeaponLockOnTarget** (16 masked with asm9's dead read, not applied): the latch's "edx and ecx" are
  a frame tie. The reloads already take the original's registers; pool and the slot offset (tv1617) are tied in the
  frame list and the original has their slots the other way round. By 2026-11-15-1233 that's the split order of the
  first colouring's dropped ranges (pool -176, tv1617 -182). The zero pushes are the dropped zero's piece cut at
  FindObjectsInRange. Thirteen forms, none better (in the draft's note).
- **745920 Resolutions**: an int local for the mask with a dead flag block reading it takes it from 18 to 2 masked:
  the dword `and` in ecx and every scratch register after it are right, but the block leaves a store in place of
  `test cl, cl` (symptom 2026-11-16-0035). Not exact, so not applied.
- The rest: no lever from #2707, #2712, #2721, #2726, #2730 or #2732 fits what their notes ask for. 45d060, 70e1c0
  and 710d50 need scheduler regions, and dead blocks are folded before the scheduler. 4629e0 needs the layout pass's
  pull. 72cae0, 5f1fa0, 4c4570 and 63e990 are rewritten by the crack. 575130 needs 12-13 fewer late temporaries, and
  dead statements only add them. 426ef0 needs symbols with no backed count. 45f380 needs forced inlining and no
  rotation. 5d9900 needs its helpers in another file. 6669d0 is x87 rule B, 4caae0 was already tried with dead blocks
  (asm9).

**Next:** 745920 needs a second use of the mask that survives the narrowing and leaves no home. For 60dc50, tv1617
needs to rank above pool when they're dropped.
