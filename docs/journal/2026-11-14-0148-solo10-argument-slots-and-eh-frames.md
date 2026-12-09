# 2026-11-14: argument slots, ebp frames and DoBulletImpact's frame (solo10)

**Done**
- I read C2.DLL's argument-slot loop (`10777162`-`107771d4`). For each argument's slot, in order, it tests the
  variable's size against the slot's `+8`, the variable's bit in the slot's conflict set (`+4`), and whether the slot's
  members meet the variable's live set (`10715a4d`). The first slot that passes all three takes the variable
  (`107773bf`). That's the rule fr1 left open, and #2170 had already put it into `frame-model.py`, using the logged live
  sets and the second packing. Over the 1531 functions in the logs of the 30 files with game drafts, 1526 gave the
  logged frame.
- The five misses were frames whose locals are reached through ebp: psInitialize, basic_string::_Copy and three
  vector::_Insert_n. There C2 gives offsets from the first slot down (`10776f27`) instead of the last, so the first slot
  is the highest. #2362 makes the tool do that, and tells the new slots by their members rather than by a negative
  offset. All 1531 match now.
- I diffed the 68 game drafts that are free (no RenderWare, none of zyqvolt's, Camera.cpp or zsrv's
  Vehicle/Automobile/Bike/Collision files) and compared frame sizes, then read each one's comment for frame or slot
  notes. Most frame notes have already been worked through with the model (PrintMap, ProcessLookAroundCam,
  ComputeResponseLeaderEnteredCar). Others are frame-sized but come from something else: ComputeAvoidSphere and
  DrawTriPlants are a loop counter, CustomPipeRenderCB is inlining, ScanForCollisionEvents is a missing test.
- `CWeapon::DoBulletImpact` (73b550) is a frame problem: 0x7c against 0x6c, 2410 bytes. Its frame log showed the second
  vBulletPath live with almost everything. Small tests found why: in a function with exception handling, the
  address-taken local declared last is live with every other variable (new symptom file). That costs a 12-byte slot and
  pushes the first packing to 120 bytes, so it's packed again without the arguments' slots. With that local's
  `Normalise()` taken out, as an experiment only, every slot is the original's and 271 bytes are left.

**Decided**
- No change to DoBulletImpact's code. A dummy later local, or a fake use of VecTarget, would be a FAKEMATCH with no
  evidence, and the forms tried didn't move the frame: one vBulletPath at the top or at the top of the else, an empty
  inline function given VecTarget's address. The draft's comment says what was found.

**Next**
- Find what the original declared after the second vBulletPath, or what else frees it of the mark. The liveness is
  worked out in `10776561`/`107778c7`, which the patched C2 could log: which escaped variables it treats as live at
  each call.
