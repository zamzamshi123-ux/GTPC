# VC6: a failing path after the return, with its own copy of a store, is an inlined callee's early return

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: flow

**Symptom:** a RenderWare draft under VC6 leaves a loop with `break` on an error and stores a result after the loop, then
calls something (`cameraExt->position = position; hint(...); return world;`). VC6 lays the error's block out between the
loop and that store, with the loop's exit jumping over it. The original has the error's block after the function's
`ret`, ending in its own copy of the store (through another register) and a jump back to the call that follows the
store. `WorldCameraSync` (750480): 34 instructions of 208 off, with `position`'s first store a few instructions early too.

**Try:** the store and the call belong to two functions. The store is the inlined callee's, written before each of its
two returns (`cameraExt->position = position; return NULL;` in the error's arm, and again after the loop), and the call
is the caller's, after the inlined call, where the callee's returns meet. Here the caller is Android's
(`if (world) { WorldSyncCamera(world, camera); }`) with the PC's hint around the call:
`hint = RWSRCGLOBAL(stdFunc[rwSTANDARDHINTRENDERF2B]); WorldSyncCamera(world, camera); hint(NULL, NULL, ...);`.
What was tried on the way: the store ahead of the `break` gives the error's block the original's instructions but
leaves it in line, falling into the second store; the store, the call and a return all in the error's arm puts the
block after the `ret` with a second, unmerged call. 750480 matched with the split, and with the two counters zeroed
at the top of the callee (Android zeroes them after the bounding box's copy, which stores `position` after the LTM's
call).
