# 2026-11-13: sdkreg, the ten register-only RenderWare drafts against the SDK objects

**Done**
- Compiled the ten units with the logging VC6 and diffed each draft against its SDK object (#2312's `oc.py`).
- `ImagePathForAllFullNames` (8030c0) and `_rwD3D9CameraClear` (7f7730) match: both were add operand orders that follow
  VC6's symbol numbers, which go by first use (symptom 2026-11-13-2023). 8030c0 takes Android's order (single-name case
  first); 7f7730 has one function-level `zTopRaster` used first in the swap chain's arm and no `clearImage` local.
- Notes on the other eight: `assignindex` (80b5d0), `_rwD3D9DecompressDXT3` (81ea70),
  `_rpMatFXD3D9VertexShaderAtomicDualRender` (816a80), `FrameSyncHierarchyRecurseNoLTM` (809780),
  `HeapFreeBlocksNewEntry` (8099f0), `RpGeometryCreate` (74ca90), `_rpD3D9GetVertexShader` (75eed0) and `RpClumpClone`
  (749f70). Each draft's FPO record was compared with the SDK object's (frame, parameters, saved registers): all agree;
  the prologue length differs for 8099f0 (10 against 6) and 75eed0 (18 against 15), the size for 74ca90 (543 against
  539), each the register difference seen from another side.

**Learned**
- Every SDK object has a static `rcsid` string in .rdata, defined ahead of the file's first function; none of our
  sources defines it. Adding it changed none of the four functions tried (p2heap, palquant, d3d9device, basync).
- 816a80's three swaps (eax/ecx/edx) aren't ranges in the colour log, so they're the code generator's scratch choice.
- 809780's priorities in full: frame 75 = 4 + 12 + 72 - 13 (live-but-unused blocks count against a range), the end 60.

**Next**
- 80b5d0: the corners need numbers below width's (symbols, not C2 temporaries) without moving the frame from 0x24.
- Other RW drafts that differ by an add's operand order or a base/index swap: read the `commute` line and change which
  local is used first.
- Helpers in `/home/owner/.cache/gtasa-pc/helpers/sdkreg/`: `fpo.py <obj> [sym]` prints FPO records; `vr.py` runs
  text-replacement variants through the logging VC6 and diffs them against the SDK object (WT hardcoded to sdkreg).
