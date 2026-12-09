# 2026-11-24: RwD3D9RasterStreamReadDDS's skip path computes w first, and the dead stores left (fmc)

**Done.** FAKEMATCH cleanup step 2 (maintainer, 2026-11-24: "right bytes and readable code are enough"), for the dead
stores. One tag is gone: #3039's dead `RwUInt32 w = 0;` in RwD3D9RasterStreamReadDDS's skip path (81f360,
d3d9dxttex.c, VC6). It was there so that w is the first-referenced symbol of the block, which orders both size
products' operands. w now holds the level's width, and levelWidth is set from it:

```c
RwUInt32 w = raster->width >> (RwUInt8)i;
...
levelWidth = w;
```

w is still referenced first, but its first value is now used. d3d9dxttex.c's try-func is 0 failed. `w = raster->width >>
i; levelWidth = w;` as two statements also matches, and so do the chained `levelWidth = w = ...` and `w = levelWidth =
...`, though in the last two the first store to w is dead again. Computing levelHeight between w and levelWidth is
5 lines off. #3039 keeps its three label and goto tags.

## Tried and left

- **#2740's dead store** (CAEBankLoader::UpdateVirtualChannels 4e0450). The store `pLoopTimes[VirtualChannel] =
  LoopStartOffset;` keeps the doubled offset in edi (`add edi, edi`), and it gives pLoopTimes the extra use that makes
  the two result pointers take edx and ecx in the original's order. Removing it leaves 11 lines. None of these
  changes that: `<<= 1`, `+= LoopStartOffset`, `= LoopStartOffset * 2`, `* sizeof(Int16)`, the product passed to the
  call, LoopStartOffset declared at loop or function scope, `Int32` or `UInt32`, or the two result stores swapped.
  LoopStartTime set to -1 ahead of an `!= -1` test, or the arms swapped, is 22 to 102 lines off.
- **#2748's dead read** (CReplay::ProcessLookAroundCam 45d760). These are 201 to 238 lines off: CamPos's sum written
  member by member (either operand first), `Offset + CVector(target)` in either order, and CamPos built from Offset's
  members.
- **#2547's d3d9dxttex.c helper** (_rwD3D9DecompressDXT1 81e720). Written in the caller with the colour test merged
  into the caller's, in either order, it's 174 or 200 lines off. A `threeColours` flag set in each arm (or set to
  FALSE first) is 10 lines off, as solo97 found: col_1's shifts are scheduled one place on (`shl dl, 3` ahead of
  `shr eax, 5`), and col_2 and col_3 swap ebx and ebp. These don't move it: the declarations reordered, pCol in the loop
  body, no pCol or two of them, the shifts folded into the reads (`(RwUInt8)(pCol->nRed << 3)`), or the flag tested
  negated. DXT1 through DXT3's GetColorBlockColors with col_3 made black in the three-colour arm is about 250 lines
  off.
- **#1067, #2730, #2732, #2751, #2881, #2970, #2721:** read, not re-tried. Their notes and pad2's release (#4067)
  record slot steering, unroller size and C1-numbering probes that a used local doesn't pay.
