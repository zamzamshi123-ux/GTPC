# 2026-11-12: what keeps d3d9device.c on the cl 13 list, and how VC6 spends its inline budget (rw19)

**Done**
- Measured VC6's `/Ob2` on generated files. It has a per-caller budget that grows with the caller's size, inlines the
  caller's own calls in source order first, and then the calls the inlined bodies bring in, last first
  ([symptom](../symptoms/2026-11-12-0130-vc6-inlines-each-level-in-turn-within-a-budget-set-by-the-callers-size.md)).
  This explains why d3d9convrt.c needed its 16-bit helper (PR #1885), with the two `D3D9SelectConvertFn` calls it
  keeps, and why `D3D9System`'s inlining depends on the call site.

**Left**
- `d3d9device.c` stays on `config/renderware-cl13.txt`. `D3D9System` (draft) inlines all three helpers that the
  original calls (`D3D9CalculateMaxMultisamplingLevels` for `rwDEVICESYSTEMOPEN`, and `D3D9ClearCacheShaders` and
  `D3D9ClearCacheMatrix` for `rwDEVICESYSTEMSTART`), so none of them is emitted. These made no difference: the OPEN and
  START bodies (and CLOSE) moved into static helpers, OPEN or START moved to the end of the `switch`, a `for` for the
  adapter loop, and `D3D9FormatDepth`'s switch written out. A `D3D9DeviceSystemFinalizeStart` helper isn't inlined at
  all, so the original doesn't have one. The draft is 0xbef bytes against 0xb90.
