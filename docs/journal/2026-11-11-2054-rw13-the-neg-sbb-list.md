# rw13: rw12's neg/sbb list

rw12's scan of RenderWare drafts' diffs for a `neg` / `sbb` the original lacks (journal 2026-11-11-2032) listed
`_rwD3D9PixelToRGB`, `D3D9Image32GetFromRaster`, `_rwD3D9ImageFindFormat`, `D3D9System` and the StreamWrite functions.

## The StreamWrite functions aren't hits

`RpLightStreamWrite` (`751e30`), `RpMaterialStreamWrite` (`74e050`), `RpGeometryStreamWrite` (`74ced0`),
`RpClumpStreamWrite` (`74aa10`), `RpWorldStreamWrite` (`762150`) and `WorldSectorStreamWrite` (`7624a0`) all end in
`neg eax` / `sbb eax, eax` / `and eax, esi` in the original too (their asm files have it). The scan read only the part
of the diff our shorter output covers. What's left in them is the 9044 compiler's own epilogue for each failed write
(2026-11-06-1805, RenderWare's compiler doesn't merge identical tails, now in docs/decompiling.md's flow section): for `RpLightStreamWrite` the last test as `light = NULL` (121 bytes), a `?:`
(119), the last test the positive way round (116, no change) and an else-if chain (119) all keep cl's shared
`xor eax, eax` epilogue.

## Changed, still drafts

- `_rwD3D9ImageFindFormat` (`7ffff0`), 581 bytes to 385: the palette search sets a flag instead of having its index
  tested after the loop, so cl no longer unrolls the 16-entry loop by 8
  ([2026-11-11-2054](../decompiling.md#loops-loops)). The rest is
  register allocation (image in ebx, depth in ebp and a 12-byte frame in the original) and the last return, which cl
  makes branchless; written as two returns it's 392 or 397.
- `D3D9System` (`7f5f70`), 1565 to 1564: `behaviorFlags = 0;` before `if (EnableMultithreadSafe)`, as in
  2026-11-08-1520, gives the original's `xor eax, eax` / `cmp` / `je` / `mov eax, 4` where the if/else of two stores
  was `neg` / `sbb` / `and`. It's compiled in the matching build (not under NONMATCHING), and that still matches.

## Tried, left

- `_rwD3D9PixelToRGB` (`7ff070`) and `D3D9Image32GetFromRaster` (`7ff450`): the 1555 alpha is
  2026-11-07-1054's one-bit store. A signed byte `(RwInt8)(pixel >> 8) < 0`, `(RwInt16)pixel < 0` (`setge`, `dec`),
  `== 0x8000`, the test inverted, `?:` and a `return TRUE` in the case all stay branchless. With the colour stores
  written in both arms, cl does branch (`test ah, ah` / `jns`, as the original), but hoists the stores above the test
  and gives each arm its own epilogue (266 bytes).
- The rights readers (`_rpReadAtomicRights` and its three siblings, 2 bytes): the 2330 form (a return in the store's
  branch and after the `if`) and an `else` after the `len` test are 13 bytes off; the first test the positive way round
  is 25 to 31; `s = NULL` for the first and `return NULL` for the second is 26.
- `PipelineCalcNumUniqueClusters` and `RwIm3DSetTransformPipeline`: read again, nothing new to try beyond rw12's list.
