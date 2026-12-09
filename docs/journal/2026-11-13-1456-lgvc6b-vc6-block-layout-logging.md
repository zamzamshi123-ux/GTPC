# 2026-11-13: VC6's logging compiler logs the block layout (lgvc6b)

**Done:** found VC6's `C2.DLL` (13.00.9044) equivalents of cl 13's block layout hooks (#2110) and logged them, in a
section of its own (`.c2blk`, after #2254's `.c2ord`; `build_blocks_vc6`/`patch_blocks_vc6` in `tools/patch-c2.py`),
with cl 13's line formats. cl 13's patched DLL is byte for byte what it was (sha256 b26d3eae...).

How the addresses were found: #2254's candidate `10713cbe` turned out to be a later pass (copy propagation and a
jcc-over-jmp rule, `10713d7a`), not the layout. The driver `1076e010` runs, after register allocation (`1072e2f0`),
`1070cdb9`, `1070ea02`, `1070eb58`, `1070ec03`, `1070ec81` and `10713cbe`, then `10716e01` -> `10717027` writes the
function out. `1070ea02` and `1070ec81` both call `1070a5c3`, a loop of up to 17 passes of `1070a5fe` with a cross-jump
flag, which is cl 13's `1075632d`/`10755fcc` instruction for instruction (a switch on the tuple's kind, labels 1Ah and
jumps 11h where cl 13 has 1Bh and 12h). Its callees mapped onto cl 13's rules one by one by what they do: `10711fe6` ->
`1074633c` (tail, with cl 13's swap and size limit of 20), `107120b9` -> `107711fb` (tail into a label after a jump),
`10712437` (sunk, through the same dependence lists), `10711883` -> `107462f3` (hoisted), `10711bc8` (other, `/O1`
only), and `1072a413` before register allocation (early); each deletes with `107137a6`. The retarget function is
`10703dac` (found as the one every rule calls with a jump and a label; it prepends to the label's list at `+1Ch`), and
`1070509e` moves all of a label's jumps. `10713812`, called next in `1070ec81`, is the layout pass: its first loop pulls
a block after a jump (`107162a9`, `1074bdd0`, the invert `107468b4`), its second moves one (`1071c8b6`) or copies a
function-ending block costed by `10710628` against `neg; sbb; and 12h; add 2` (cl 13's limit, the same bytes). The
`known` rule (`10721ca6`) was found by logging every caller before register allocation on a flag test.

**Checked:** 36 RenderWare units compiled with the logging copy, logging, equal stock VC6's objects section by section
and symbol by symbol (`same6.sh` + `coffcmp.py`, below). `order final` matched the listing's labels, in order, for all
256 functions of bamatrix, baclump, d3d9device, rpmatfx and bageomet (`ordchk.py`).

**Validated:** `_NodeCreate` (806de0), the draft #2241 put down to block layout: its early `return FALSE` gets a copy of
the epilogue (`copy ... for jmp@432 cost=8`); with the body under `if (result)` the test branches to the shared return
as the original's does, leaving the allocator's difference the draft's comment describes. `_rwD3D9Im2DRenderOpen`
(7fb480, "block layout, which VC6's log doesn't cover"): the copy goes to the success arm's `jmp@112`, where the
original's goes to the close arm, which by these rules needs that arm to end in a jump of its own to the return (not
found; turning the test round or a return in the else don't give it). `RwD3D9SetLight`'s FAKEMATCH (#1915): the natural
form makes the copy's block one nothing falls into, so it's pulled after the growing loop. Symptom of the same time.

**Not done:** `move` came up once in 36 files, so it's barely tested; `10713d7a`'s other rules, `1070eb58` and
`1071b6f3` aren't logged beyond their retargets; the kinds 13h and 18h that stop a copy aren't named.

**Helpers:** `/home/owner/.cache/gtasa-pc/helpers/lgvc6b/`: `lc6.sh <src> <tag> [flags]` (a VC6 logging compile with a
listing into build/lgb), `same6.sh <srcs>` + `coffcmp.py` (the stock comparison; edit the worktree path), `ordchk.py
<log> <cod>` (`order final` against the listing), `b1.c`-`b4.c` (test files).
