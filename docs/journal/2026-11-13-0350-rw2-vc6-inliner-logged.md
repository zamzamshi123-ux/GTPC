# 2026-11-13: rw2, VC6's inliner found and logged

Task: rw1's pass left most of RenderWare's drafts differing only in what VC6 inlines, and the logging VC6 had the
constants and the register allocator but not the inliner. Find it in VC6's `C2.DLL` (13.00.9044) and log its decisions.

**Done**
- Found it from cl 13's shapes. cl 13's verdict (`107715e6`) ends in a test of the callee's size word against 40 and a
  global against 35000 (`107719b6`); the same two constants are in VC6's `1075cdd1`, and that's all of VC6's verdict. The
  `inline.c` asserts (`1077d427`, `1077d68b`) are in cold blocks the DLL's own profile-guided layout moved away, so they
  only say where the expansion is. `-inls` and `-inlt` are in the option table (`107c4774`, `107c4778`) with no reader,
  which is why `/d2inls` and `/d2inlt` never changed anything.
- How it decides (docs/decompiling.md#vc6s-inliner, docs/symptoms/2026-11-13-0349-*): a size per function from the front
  end, a budget of twice the caller's size (1000 to 35000), callees of 40 or less free, bigger ones charged, calls taken
  in order, a callee's own calls looked at with the budget left divided by the calls the caller has left.
- `tools/patch-c2.py` logs it in VC6's `.c2log` section with three hooks: `inline` (`10740fba`, a function and its
  budget), `caller` (`1075ccb7`, each verdict with the callee's size, the budget, the depth and its limit, the calls left,
  the running total and the callee's flags) and `call` (`1073899c`, whether it was expanded and the budget after).
  `tools/logging-cl.py` only has its description changed.
- Checked: cl 13's patched DLL is byte for byte what `origin/main`'s patcher makes (sha256 ac704958...). VC6 objects from
  the logging copy, logging, against stock VC6's with the build's flags and `/DNONMATCHING`: the same sections,
  relocations and symbols for d3d9rendst, bageomet, rpmatfx, batextur, baclump, d3d9dxttex, d3d9device, bameshop,
  d3d9vertexshader, d3d9convrt, p2define, baworobj, skind3d9, basync and effectPipesD3D9; d3d9rendst.obj byte for byte
  but for the COFF timestamp, the time in its comment and the output folder's name.

**Learned**
- VC6's size is a count of the source as written, so two forms with the same code can differ in it: the log gives the
  number, and scratch files what each form costs (the symptom file has a list).
- A function of 175 or more is never offered for expansion; 174 is.
- The log explains `_rwD3D9RenderStateOpen` exactly: 1964 of budget, eighteen `RwD3D9SetRenderState` at 76 and eight
  `RwD3D9SetSamplerState` at 71 leave 28. The original expands sixteen and one, so its sizes differ from ours: for the
  seventeenth to be refused with ours at 76, its `_rwD3D9RenderStateOpen` would be 608 to 645 against our 982.

**Decided**
- The tools change is its own pull request, for the maintainer to read by hand: it only adds to the VC6 half of
  `patch-c2.py` (constants, one function, three `jump` lines) and leaves cl 13's half alone.

**Next**
- Use it on the RenderWare drafts that differ in inlining (rw1's table), d3d9rendst.c first.
