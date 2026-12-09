# 2026-11-13: third pass (T2/T3/T4): ProcessLookAroundCam from 193 instructions off to 17, ScanWorld isn't a T2 case

**Done**

- Of the candidates named for missed-techniques T2, T3 and T4 (5d9900, 6d05e0, 563950, 6a8c00, 5f8900, 527fa0, 690fc0,
  457410, 5d9780, 6ee5a0, 554fe0, 6f86a0), all but `CRenderer::ScanWorld` (554fe0) had been claimed in the last six hours,
  and 51b850/527fa0 are in Camera.cpp, so they were left. From T3's wider list, `CReplay::ProcessLookAroundCam` (45d760,
  replay.cpp) was free.
- 45d760, still a draft: 759 -> 592 differing bytes, and 193 -> 17 instructions of a sequence diff
  (`helpers/s24/sd.py`; 6 of the 17 are unlinked relocations). Two changes:
  - `CVector CamPos = Offset; CamPos += CVector(target);` instead of `CamPos = CVector(target) + Offset;`. The original copies
    Offset's three stores into CamPos's slot (`mov edx, [Offset.x]; mov [CamPos.x], edx`) and then adds the target. This
    takes the frame from 0x90 to the original's 0x84, with every slot but one in place.
  - `(CMaths::Sin(h) * CosPitch) * dist`: the original multiplies by `st(1)` (CosPitch) before the distance.
- 554fe0: no change. It has no loop, and its two float tests already compile to the original's.

**Learned**

- `frame-model.py whatif` gives the original's whole frame for 45d760 only if Dir has 2 references fewer than
  `Dir *= 0.25f` gives it (the form that stores the scaled z into Dir.z, as the original does). With Dir 1 reference
  fewer and Right 1 more, it gives the original's frame too. So the extra references decide which slot is made newest,
  and the first block's 1-reference temporary goes into that slot.
- The y and z sums of `CamPos += target` are a rank tie in the commute log. A rank there is the symbol number times 32:
  CamPos+4 is `$559`, giving `1.45e0`, against the temporary's `$555`, `1.4560`. x already goes the original's way
  (`$486` against `$484`).

**Next**

- 45d760: the 15.0 arm's block placement (ch12's note), the y/z tie, and Dir's reference count. A form that stores the
  product's z into Dir.z without adding Dir's references would settle the frame.
