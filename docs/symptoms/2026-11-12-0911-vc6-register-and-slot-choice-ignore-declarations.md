# VC6's register and shared-slot choices ignore declarations; the code moves them

Folded into docs/decompiling.md#compiler on 2026-11-15.

Family: registers

**Symptom:** a large RenderWare draft under VC6 has the original's instructions in the original's order, but esi, edi
and ebp are rotated wherever three function-level locals are live, and pairs of locals with disjoint lifetimes share
each other's stack slots the other way round. Seen in `RwD3D9RasterStreamReadDDS` (81f360, d3d9dxttex.c): the original
has raster in esi, the FOURCC path's convert flag in edi and isCubeMap in ebp, and VC6 gave convert esi, isCubeMap edi
and raster ebp; pixelFormat and stride, and numBlocks and block, were in each other's slots.

**What didn't move them:** swapping the declarations (raster before convert, pixelFormat after stride, numBlocks before
block), renaming locals, `raster = NULL` at the declaration, and 32 more prototypes ahead of the function. Each gave
the same bytes, so cl 13's rule that the symbol number mod 64 orders registers (#693) doesn't carry over to VC6.

**What did:** changes to the code itself. Making a DXT1 block's `bits` a `RwUInt32` (with `(RwUInt8)(bits & 0x3) ==
0x3`, which gives the original's `and ebx, 3` / `cmp bl, 3` / `shr eax, 2`) put pixelFormat, stride, numBlocks and block
in the original's slots, and moved level out of its own. So the slots and registers follow the weights of the uses: fix
the code first and look at the frame (`try-func.py --frame`) after each change, not before.

Two smaller forms from the same function:
- `RwBool fullBlocks = TRUE;` at the top of its block put the original's `mov ebp, 1` before the `RwRasterLock` call
  whose result follows it in the source; `fullBlocks = TRUE;` after the call put it after.
- Where the original pushes a call's arguments in each arm and jumps to one shared call (`push edi; push ebp; push ecx;
  jmp`), each arm has its own `RwStreamRead(...) != size` test, and an arm laid out after the else is a test written the
  other way round (`if (f != D3DFMT_DXT1 && ... && f != D3DFMT_DXT5) { ... } else { ... }`). That took the draft from
  94.4% to 97.8% of its instructions in place.
