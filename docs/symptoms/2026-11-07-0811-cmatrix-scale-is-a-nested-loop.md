# CMatrix::Scale is a loop in a loop, which keeps the outer one from unrolling

Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-15.

Family: loops

**Symptom:** a scale of a CMatrix's three axes comes out fully unrolled (nine `fmul`s), where the original keeps a loop of three
`fmul`s per axis: as a pointer and a down-counter in the out-of-line copies (`459350`, `5a2e60`), or indexing a local matrix
from `esp` (`[esp + eax*4 + 0x40]`, `eax` counting up to 12) in `C3dMarkers::DirectionArrowsDraw`. Android's
`for (i < 3) { (&xx)[i*4+0] *= s; ... [i*4+2] *= s; }` unrolls, as do a 2D array, a stepped pointer and an unsigned counter.

**Try:** an inner loop: `for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) (&xx)[i * 4 + j] *= s;` matched `459350` exactly
(tested on a stand-in struct). The inner loop is unrolled and the outer one isn't. `Scale(sx, sy, sz)` (`5a2e60`) matched only
with a dummy one-pass inner loop around its three statements, so its real shape is still unknown; it's declared without a body.
`CMatrix::operator*=` and both `Scale`s are header inlines: `C3dMarker::Render` calls their out-of-line copies (`411a80`,
`459350`, `5a2e60`, filed under other files), and `DirectionArrowsDraw` inlines `*=` and `Scale(float)`.

**Later (2026-11-12, dc4):** `Scale(sx, sy, sz)` (`5a2e60`, ProcObjects.cpp's copy) matches with `Scale(float)`'s current
form, `for (int32 i = 0; i < 12; i += 4) { (&xx)[i + 0] *= sx; (&xx)[i + 1] *= sy; (&xx)[i + 2] *= sz; }`. But giving it a
body changes three functions elsewhere, as header additions do through symbol numbers: `CStats::ConstructStatLine` (the
#1259 pad), `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTask` (the #1602 pad) and `CCam::Process_DW_CamManCam`
(51b120, 113 bytes, which has no pad: see 2026-11-12-0805-any-declaration-camera-cpp-gains-flips-process-dw-cammancam).
So it stays declared without a body and the copy stays in asm (backed out of #1955 at the maintainer's request).
