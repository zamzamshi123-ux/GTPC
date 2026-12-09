# 2026-11-23: #3750 (cam) Camera.cpp's order under the leaf Timer.h accessor

**Job:** #3916 (cpy) wrote Timer.h's NonClipped elapsed accessor as the member read, the original's form. That changed
which of Camera.cpp's functions wait for a precompiled inline (docs/symptoms/2026-11-23-0222-a-precompiled-*), and the
file went from 68 to 82 functions out of place. Find the best order under the new timing.

**Measured** (`link7.py --compare` on ecf8ab730 / this branch):

| | main | branch |
|-|-|-|
| functions out of place, whole tree | 823 (146 objects) | 772 (146) |
| Camera.cpp's own | 82 of 221 | 31 of 221 |
| count windows (`count-windows.py --only Camera.cpp --shifts -32:31`) | 518500 -24 +26, 51a740 -12 +0, 51b120 -21 +21, 51b850 -16 +19 | the same |

**Done:**
- `reorder.py src/Game/Core/Camera.cpp --rounds 2` found nothing: its neighbour order (82 to 70 predicted) flipped
  ProcessArrestCamOne (518500, 5 bytes at +62a), and its address order stayed at 82. What held it was the placement
  rule, not the model: with the rule off, the model predicts 19. Camera.cpp has its declarations and data among its
  functions (class CIdleCam and CHeliCamSettings, enums, `#define`s, externs, and 180-odd data definitions down to
  line 5800), and a function can't move above a declaration of a name it uses. The functions defined after them
  (CIdleCam's members at 50a160-50a360, the col-vars setters at 50cb60-50cca0, the ducking ones, InitCameraVehicleTweaks
  to TakeControlAttachToEntity) used to wait, and now come out at once, where they're defined.
- Gathered every non-function item between the first function and ProcessArrestCamOne (518500, the first count-fragile
  function), 222 of them, ahead of the first function, in their order. That alone keeps every byte (try-func and
  build.py, the .data and .bss included): cl lays out a unit's data in its definitions' order whatever functions come
  between them, and none of the moved items crosses a count-fragile function, so the symbols ahead of each are the same.
- Searched again with the placement rule plus one more: every function keeps its side of each count-fragile function
  (scratch `gen2.py`, reorder.py's model with that constraint added to its violations). 74 predicted before the
  gathering, 30 after; compiled, 31, every function matching. The one static guard renumbered
  (`?$S16@?1??KeepTrackOfTheSpeed@...` to `?$S37`) is renamed in config/data/. The four windows are unchanged.
- A comment at the gathered block says what it is; two comments that said where functions were relative to it now say
  where they were.

**Learned:**
- reorder.py's placement rule can block most of a search: a file whose data is defined among its functions can't be put
  in emission order until the data moves. The data's place among the functions doesn't matter to cl's output, only its
  order among itself
  ([symptom](../symptoms/2026-11-23-0806-a-files-declarations-among-its-functions-block-its-reorder-and-can-be-gathered-ahead-of-them.md)).
- For a count-fragile unit, "every function keeps its side of each fragile function" is a constraint that keeps the
  windows for free: the order changes, the set of symbols ahead of each fragile function doesn't. Without it, the best
  orders (27 predicted) move IsTimeToExitThisDWCineyCamMode below ProcessArrestCamOne or Process_DW_CamManCam above it,
  and 518500 flips. Four functions weren't worth a payment.
- What's left: 27 functions the model has waiting on their own, most of them a run released together after line ~5600
  (CalculateGroundHeight, GetCoreDataForDWCineyCamMode, IsTimeToExitThisDWCineyCamMode, the DW cameras with three of the
  four fragile ones, Process_1rstPersonPedOnPC, FollowPedWithMouse, WheelCam, ConeCastCollisionResolve). By pch3 they
  wait for a precompiled inline, which comes once the unit's own IL reaches its place in the header: an include or
  code the original's unit had ahead of them that ours lacks, not an order.

**Next:** gathering the items below 518500 (gHCM, the CVector constructors' data, a few externs) would cross the fragile
functions and needs the windows rechecked; the 27 waiters are pch3's question.
