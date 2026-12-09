# A function-scope local's loads wait for stores through a pointer; a block-scope local's don't

Family: order

**Symptom:** a load from a stack local issues after a global's load where the original has it first. In the
logging compiler's `sched node` lines, the global's load has every later store through a pointer as a successor
(it may alias them), but the local's load has only its own store and the next write of its register, so its
`(height + succs) * 1024` is about 10 short. `sub_45d060` (45d060, replay.cpp), mode 2: Right.z (38 + 2) against
m_cameraMatrix.tx (37 + 13), with the twelve `pMatrix->...` stores after them in the same region (5 bytes).

**Try:** declare the local at function scope. cl 13 gives a function-scope local's loads (`_Right$[esp]`, with no
number) an edge to every later store through a pointer, and a local declared in a block (`_Right$85656`) none. Taking
its address doesn't change this: block-scope Right was passed to calls, and its address stored in a static pointer,
and still had no such edges. At function scope Right.z had 38 + 14 and went first, and 45d060 matched (FAKEMATCH
#2895). This corrects 2026-11-13-1533's last paragraph, which said a frame local never gains alias successors. The
same edges show on ProcessLookAroundCam's CamPos (12 pointer stores). That's the other way to tell where a local was
declared: when a local's loads wait for pointer stores in the original, its scope is wider than the block.

(fm-2895, 2026-11-18) Corrected by 2026-11-18-1531: what counts is the pointer's scope. A local declared in the
pointer's block, or an outer one, gets the edges even when that block isn't the function's.
