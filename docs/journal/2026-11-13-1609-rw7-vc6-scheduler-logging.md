# 2026-11-13: VC6's logging compiler logs the scheduler (rw7)

**Done:** found VC6's `C2.DLL` (13.00.9044) equivalents of cl 13's scheduler hooks (#2107, lgx87) and logged them with
cl 13's line formats, in a section of their own (`.c2sch`, after `.c2blk`; `build_sched_vc6`/`patch_sched_vc6` in
`tools/patch-c2.py`). cl 13's patched DLL is byte for byte what it was (sha256 b26d3eae...); deps/ isn't touched.

How the addresses were found: cl 13's weight table (`10853750`, picked in `10751f78`) has the default model's
`23,10,10,-1,-2,15,0`, and the same nine words are in VC6's `.rdata` at `107b69a8`, in a table at `107b6978` that
`1070ecdd` indexes by the CPU model and stores at `107b1a00`, with the width at `107b1a08`. Of the code reading
`107b1a00`, `10714f6a` is cl 13's priority function `1075f8e0` (the same node offsets: `+34h` height, `+22h` successors,
`+3Ch` flags, `+28h` and `+2Ch` the priority, and the same shift helper), its caller `10714976` the scheduler (cl 13's
`10760964`, called once, from `10713cbe`), which per region (`10714d7c`) builds the graph (`1070eebd`), gives the
priorities and calls the issue loop `1071586c` (the region in ecx, as `[ecx]` and `[ecx+4]`); its call of `10715a7c`
(ecx the cycle) is the pick, which walks the ready list from `107b1b8c` to the region's end `107b1b6c` and fills
`107b1b74`. The listing's instruction printer was found from the `"%s PTR "` string: its user `107a2319` is called by
`107a23b5`, the operand printer, whose callers' first is `107a1ad4`, cl 13's `10814955` (operand count table, `, `
separators, the column at `107c47f0`); its printf `10781c55` writes to `107ae3e0` and starts a segment unless `107ae3e4`
is `107ae5d0`, as cl 13's `107fba7d` does, so the hook lends it the log the same way.

**Checked:** 15 RenderWare units (bamatrix, bacamera, bavector, baclump, d3d9device, p2define, basync, rpmatfx, palquant,
bageomet, d3d9vertexdeclaration, bamemory, nodeD3D9AtomicAllInOne, d3d92drend, batextur) compiled with the logging copy,
logging, equal stock VC6's objects section by section and symbol by symbol (`.debug$S` aside). The issue order was the
listing's in every region of 4 or more instructions but at a few blocks' ends, where a later pass deletes a copy: 24 of
28 functions in bamatrix.c, 24 of 26 in bacamera.c, 70 of 76 in baclump.c, 61 of 66 in d3d9device.c.

**Learned:** the symptom file of the same time; docs/decompiling.md#vc6s-scheduler. The nodes rw6 counted are visible:
`#611 paren`, the front end's bracket, stays in the block as a pseudo-op through scheduling and takes an issue slot.

**Next:** use it on rw6's four FAKEMATCHes (#2274, #2275, #2287, #2291).

**Helpers:** `/tmp/claude-1000/-home-almamu-Development-Projects-gtasa-pc-matching/77371225-d804-4e4b-b349-f2e93d4f0dfd/scratchpad/rw7/`:
`same6.sh` + `coffcmp.py` (the stock comparison), `schedchk.py <log> <cod>` (the issue order against the listing),
`log.sh`/`mlog.sh` (a logging compile of a source or a test file), `cdis.py`/`xref.py` (capstone disassembly and
cross-references of a DLL).
