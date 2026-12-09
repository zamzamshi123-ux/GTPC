# 2026-11-13: rw4, baworobj.c: WorldCameraSync matches, from where the error path's block is

Task: carry on rw3's pass over RenderWare's drafts, the ones its triage says differ in order first. Claimed on #344.

**Done**
- `WorldCameraSync` (750480, 656 bytes) matches and is accepted. No FAKEMATCH.
- What it needed (docs/symptoms/2026-11-13-1202-vc6-a-failing-path-after-the-return-*): the original has the
  out-of-memory path after the `ret`, with its own copy of `cameraExt->position = position`, jumping back to the front
  to back hint's call. So the store is `WorldSyncCamera`'s, before each of its two returns, and the hint and the world's
  test are `WorldCameraSync`'s, round the inlined call (the test is where Android has it). The two counters are zeroed
  at the top of `WorldSyncCamera`.
- Kept from the earlier passes, each still needed (tried back to Android's form one at a time): `outside` set from the
  comparison and then tested, and the view point's side as two tests with the left subtree's arm first.

**Learned**
- A block's place says which function a statement belongs to: code that two paths of an inlined callee jump to is the
  caller's, and what each path does before the jump is the callee's own, even when both do the same thing.
- The earlier notes had the world's test inside `WorldSyncCamera` because that gave `cmp esi, ebx` against `nStack`'s
  zero; the caller's test gives it too once the counters are zeroed first.

**Differs from Android's source**
- Android's `WorldSyncCamera` leaves the loop with `break` and stores the position once; it zeroes the counters after
  the bounding box's copy; it sets `outside = TRUE` inside the test; and it picks the subtree with
  `viewPointIsHigher ^ goBackToFront`. It has no hint. None of these compiles to the PC's code under VC6.

**Next**
- The other drafts the triage puts down to order: skind3d9.c's two, nodeD3D9AtomicAllInOne.c, p2dep.c,
  nodeD3D9WorldSectorAllInOne.c, d3d9dxttex.c's DDS reader and rtbmp.c.
