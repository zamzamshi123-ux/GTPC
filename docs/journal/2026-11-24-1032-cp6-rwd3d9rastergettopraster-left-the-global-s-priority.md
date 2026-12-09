# 2026-11-24: rwD3D9RasterGetTopRaster left, and why: the global's colour priority (cp6)

**Done:** nothing in src/; #2892, the last inline copy the original lacks under LINK 7.0: d3d9raster.c's `rwD3D9RasterGetTopRaster`
(4cd360), which rwD3D9RasterCopyQuad (4caae0) inlines at both of its walks, is left: the helper stays. This records what
was checked and the mechanism, so the next pass can start from it.

## Learned: where the walk came from

- **No SDK macro.** deps/rw36's headers have only `RwRasterGetParentMacro` (`((_raster)->parent)`, one read) and the
  `RwRasterGetParent` function; no walk, nothing named for a top raster.
- **RenderWare's own CopyQuad had no helper.** The SDK's d3d9raster.obj (rwcore.lib, VC6) keeps a symbol and a section
  for each of its static functions (rwD3D9RasterCtor, rwD3D9RasterRenderGeneric, rwD3D9RasterCopyQuad,
  D3D9RasterClearGeneric, ...), and none of them is a parent walk. VC6 writes out a static helper even when every call is
  inlined (cpy4), so RenderWare's text walked in the function. Its CopyQuad (a later revision) reads the target's first
  parent through the global's register too: `mov ebx, G; mov ebp, ebx; mov ecx, [ebx]; cmp ecx, ebx`.
- **No other object owns a copy.** cl 13 (C, /J, /O2) writes the helper's body out under `static`, `__inline`,
  `static __inline`, `__forceinline`, `static __forceinline` and `extern __inline` alike (cpy4 measured VC6, this is
  cl 13), and the original's .text has no out-of-line parent walk at all (every `mov r1, [r2]; cmp r1, r2` loop with a
  `jne` and a `ret` within eight instructions: none). So the call site was written out, and the copy can't be moved to
  another unit.

## Learned: why no written-out form gives the bytes

The best written-out target is cpy4's and cpy5's `parent` local (101 bytes): its walk is the original's, and only the
source walk's register is wrong (edx and a `mov edx, ecx` where the original has ecx). The colour logs say why:

- cl 13 colours in rounds (docs/symptoms/2026-11-24-1032); a round ends at the pick that takes a register some range still in the list needed last.
  In the helper form round 2 ends when `__RwD3D9CurrentRasterTarget`'s range (prio 33, weight 8) takes ebx, so
  srcTopRaster's piece (52) is coloured in round 3 ahead of the cube/face byte's tv331 (32, 30) and gets ecx.
- Written out, that global range is weight 4, prio 23: the rotated loop's guard reads the parent and compares through
  the loop variable, not the global. The face byte is coloured first and takes ecx.
- Proof by probe (scratch only): the `parent` form with two stores of the global into scratch globals after
  `dstTopRaster = _RwD3D9CurrentRasterTarget;` makes the range weight 8, prio 35, and srcTopRaster's piece gets ecx.
- The helper's inlined parameter is a `$T` initialised from the global, and after the loop is rotated its copy is
  substituted into the guard: the global's range gains the guard's two references and the `$T` keeps its weight (30). A
  named variable's copy isn't substituted. Writing the guard on the global by hand (`parent = G->parent; ... if (parent
  != G)`) moves those references off the loop variable instead (weight 26, prio 28), which is then dropped in round 1,
  and the global (35) takes ebp: 504 bytes.

## Forms tried (about 250, a scratch copy compiled with tools/logging-cl.py)

All plateau at 101, 102, 480, 497, 498, 499, 504, 546, 547, 573 to 580 or 633 bytes: a `parent` local in every
declaration, initialisation (from the variable or the global, before or after the copy) and test order, `while` and
guarded `do`, a guard on the global, on the variable or on a `const` copy of the global (which is folded into the loop
variable), else-arm stores of the global, an `if (parent == G)` arm, `while ((parent = RwRasterGetParent(t)) != t)`,
the file's own `do { t = t->parent; } while (t != t->parent)` (extra load), the after-loop `topRasExt` line written in
both arms, and six source-site forms crossed with four target forms. Scripts in ~/.cache/gtasa-maintainer/cp6/.

## Measured

`link7.py --emulate-order --emulate-copies --compare` on 208c7f645: `.text` 0xa bytes differ (first at 837e3f), as
before. Without `--emulate-copies`, the only address shift is 4cd360 +0x10 (`_rwD3D9NativeTextureGetSize`, behind the
copy). Nothing changed, so there is no after.

## Next

- 4cd360 rwD3D9RasterGetTopRaster (#2892). What a form needs is two more references of the global's range in the walk's
  entry block that don't come off the loop variable, or anything else that ends colouring round 2 before tv331.
