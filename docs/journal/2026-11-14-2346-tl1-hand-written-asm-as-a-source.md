# 2026-11-14: Hand-written asm as a source; RenderWare's nine `_rwcseg` routines match (tl1)

**Done**
- `build.py` takes a `.asm` file of `src/`: ML assembles it with asm/'s flags (`vc7.ML_FLAGS`), and
  `coff.split_functions` rewrites the object with a section per function (a public symbol of a code section to the next
  one), with cl's section names, so that `ready_object`, the script, `try-func.py` and `--accept` treat it as cl's code.
  It refuses a branch from one function to another that ML resolved without a relocation, bytes before the first
  function, a relocation across two and a relative one to the segment itself. `ci-pr-files.py` takes `.asm` sources.
- A placed slot at the end of its output section whose fill is 00 isn't padded by the script: the file only has the
  section's zeros up to its file alignment. `_rwProcessorForceSinglePrecision`'s slot is 3022 bytes to 858000, and the
  file's `_rwcseg` ends at 857600; padded, everything after `_rwcseg` moved by 0xa00 in the file. The asm had stopped
  its zeros at 857600.
- The nine routines moved to `src/RenderWare/driver/common/x86matvc.asm`, `x86matml.asm` and `baprocfp.asm`, the SDK's
  own files (`rwcore.lib`'s objects have that `.file`), with `RwV3d`/`RwMatrix` as `STRUCT`s, named parameters and
  labels, and `_rwdseg`'s two words as `_rwFPUCtrl` and `_rwFPUSaveState`. All nine match on the first try and are
  accepted: 857000, 85707f, 8570ef, 857160 (the four transforms), 8571c4 (`_rwX86AsmMatMul`, the library's name for it),
  8572a0, 857404, 85742b (`_rwProcessorRelease`, which d3d9device.c's alias already called it) and 857432.
- docs/decompiling.md has a section on it: when a function may be asm, the evidence, and how to write one.

**Learned**
- `rwcore.lib`'s `x86matvc.obj`, `x86matml.obj` and `baprocfp.obj` are the game's 857000-857451 byte for byte, with the
  linker's `0CCh` between them; their `@comp.id` is 2a2263h (build 8803, ML 6.15's), not VC6's 48/49, and their segments
  are dword-aligned. VS.NET 2002's ML gives the same bytes.
- Each transform returns its second argument (`pointIn`/`pointsIn`), not the output.
- MASM needs `.model flat` (or an `ASSUME`) to name data of another segment (A2074 without).

**Decided**
- Status `matching`, not a new one: every tool that reads config/matched/ takes `matching` as "placed from src/, the
  original's bytes", which is true of these, and a new status would have to be taught to the build, try-func, report.py,
  make-patch.py and the rest for no difference in what they do. The source's `.asm` says how it was made.
- Splitting in the tool rather than a segment per function in the source: the source keeps the original's one
  `_rwcseg` per file, as the SDK's objects show it.
- Checked that it rejects: a source with `fmul st(0), st(1)` for `st(2)` DIFFERS at +1d, and one with a `jmp` from
  TransformPoints into TransformVectors stops at the split.

**Next**
- Nothing else of RenderWare is assembly: of the SDK's libraries, only these three objects have ML's `@comp.id` (the
  others in rpworld.lib are D3DX and its libraries, which are imported, not decompiled). `_rpSkinIntelx86MatrixBlend` is
  rpskin.lib's `x86matbl.c` compiled by VC6 (48), so it stays C with its `__asm`.
