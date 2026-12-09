# 2026-11-13: VC6's logging compiler logs the operand order (lgvc6)

**Done:** found VC6's `C2.DLL` (13.00.9044) equivalents of cl 13's operand-order hooks (#2115) and logged them, in a
section of its own (`.c2ord`, after `.c2log`; `build_order_vc6`/`patch_order_vc6` in `tools/patch-c2.py`). cl 13's
operand printer is now `order_strings`/`order_describe`, shared by both with a layout table; cl 13's patched DLL is byte
for byte what it was (sha256 b26d3eae...). How the addresses were found: the top-level driver `1076e010` (current
function in `107c44bc`) runs `1071cd72` (with the inliner) and `1073e0ee`; both call `1071d3dd`, which walks the tuples
setting the line (`107c44b4`, and `107c44a8` counted from the compile's start, which `10717fc9` maps to a file line), as
cl 13's `10714bd5` does. A search for cl 13's rank's `and esi, 380h / neg / sbb / inc / shl 10h` found VC6's rank
`1071f734` and hash `1071f7f0`, and their callers the two rank-and-sort functions `1071fd83` and `1071f5e8`, which sort with
`10725527` and `10724175` at `1071f712`, `1071f727` and `1071fedf`. The float lowering's swap is the call at `1079fcfd` (from
`107651a3`, found by cl 13's `test dl, 1Eh` before the unlink `107274da` and append `1070276d`). Details are in
decompiling.md's "VC6's operand order".

Opcodes: commutative 622, 624, 627-629, 639, 640 (`1071ee60`), cl 13's less 8; `cvt`, `neg`, `paren` 608, 610, 611,
found from logged test files. The tree hash adds the opcode less 583.

**Checked:** 14 RenderWare units (bamatrix, bacamera, d3d9vertexdeclaration, bamemory, baclump, p2define, bavector,
basync, d3d9device, rpmatfx, rphanim, nodeD3D9AtomicAllInOne, p2dep, palquant) compiled with the logging copy, logging,
equal stock VC6's objects section by section and symbol by symbol (`.debug$S` and timestamps aside). Test files'
code loaded what the log put first, the lowering's swap included.

**Validated on #2241's drafts:** `RwFreeListForAllUsed` (801e90, "reassociation") and `MatrixInvertGeneric` (7f2160)
match from what the log said (symptom of the same time). `CameraBuildPerspClipPlanes` (7ee740) and
`_rpD3D9VertexDeclarationInstV3dMorph` (753b60) are explained but not fixed (decompiling.md). `RwMatrixRotateOneMinusCosineSine`
(7f1d00) and `CameraSync` (7ee5a0) differ in scheduling, not operand order: their first differences are integer stores
placed among x87 code.

**Learned:** VC6 rewrites each tree up to a hundred times, so a source line's `commute` lines repeat a lot (thousands per
file); the last for a line and operation counts. VC6 reads members through its own address temporaries, so products of
`[tv<n>+0]` reads order by `n` mod 4.

**Not done (blocks):** VC6's block layout isn't logged. Candidates, not confirmed: `10713cbe` (from the driver, after
register allocation) calls `10713d7a`, `10714976`, `107164e2`, `1071676a` and `10716adc`, which look like cl 13's
`10756ee4` sequence (jump optimiser, cross-jumping, layout, label clean-up). VC6's machine-instruction kinds differ from
cl 13's (no `cmp byte [x+8], 1Bh` label tests in the same places), so cl 13's `DELETE_RANGE`/`RETARGET` patterns don't
find their twins by bytes.

**Helpers:** `/home/owner/.cache/gtasa-pc/helpers/lgvc6/`: `same6.sh` + `coffcmp.py` (stock comparison for VC6; edit
its worktree path), `pz.py` (pos.z bracket forms through try-func), `t1.c`-`t3.c` (the test files).
