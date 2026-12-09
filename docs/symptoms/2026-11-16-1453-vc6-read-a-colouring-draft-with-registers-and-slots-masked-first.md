# VC6: read a colouring draft with registers and slots masked first

Family: locals

**Symptom:** a RenderWare draft whose SDK object has the game's bytes is hundreds of lines off, the notes say it's
colouring and frame layout from the first block on (several passes of colour, spill and frame logs, and a greedy
volatile search, moved nothing for good), and the flow and the calls are the SDK's.

**Try:** diff it against the exe with every register name replaced by one token and every `[esp+n]` by one slot
token, before reading any colour log. What's left are the source's own differences, which the register noise hid,
and each one moves the colouring. In `_rpD3D9SkinGeometryReinstance` (7c90d0) that left 173 of 369 lines, and every
one of them was a statement:

- an immediate: `test ..., 0FF2h` in the SDK object, 0FF6h here (the tangents' lock mask had rpGEOMETRYLOCKNORMALS,
  which isn't in it); the same mask was wrong in `_rpD3D9SkinAtomicCreateVertexBuffer` (7c9680);
- a loop the SDK object counts in a register it never stores (`inc ecx; add edx, 4; cmp`), where ours stored the
  counter to n's slot each pass (n's address is passed to GetDeclaration, so it lives in memory): the texture
  coordinates loop has a counter of its own. That one change took 369 to 170 lines and the frame to the SDK's
  (lockedVertexBuffer at 18h, not 14h), as the frame sort counts memory references;
- a member read again after a store through a byte pointer (`mov esi, [edi+30h]` twice around `mov byte ptr [esi],
  0`): the clamp writes through skin->skinSplitData.matrixRemapIndices, and the loop's pointer is read after it;
- two zero registers (`xor eax, eax` for two NULL stores, `xor ecx, ecx` for n = 0) where ours shared one: the
  array is cleared with a memset, whose inline expansion has its own zero.

The last 24 lines were a scratch rotation in one loop's setup, found with a sweep of statement orders (FAKEMATCH
#2854). In 7c9680 the same reading shows the CPU-skinned branch's `stride += 12` and `geometryFlags |= 4` aren't
folded into the positions' stores in the SDK object (`add [ebp+8], eax`, `or word ptr [ebp+0ch], cx`) where VC6 here
stores 24 and 6, which is why its 4 and 12 have no registers and numStreams keeps one (open).

Scratch script: scratchpad/asm26/nd.py (`nd.py SRC ADDR SYMBOL`), and `MASK=1` for the same scoring in vs.py.
