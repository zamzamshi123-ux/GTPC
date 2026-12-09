# 2026-11-15: evidence for RenderWare declaration order, and 7c78a0's stores (rwext)

**Done:** looked for evidence of the original declaration order behind 749f70 `RpClumpClone` and 7ffff0
`_rwD3D9ImageFindFormat` (#2606's range-number rule), and classified 7c78a0's last gap. 7c78a0 matches. The other two are
notes only.

- 749f70: all the evidence puts atomicTKList BEFORE clumpTKList, so the swap that gives 0 isn't the original's.
  rpworld.lib's baclump.obj has atomicTKList at .data+0 and clumpTKList at +18h, and its symbol table lists the
  initialised statics in exactly reverse source order. libGTASA's DWARF has them on lines 183 and 191, and the exe's
  .data has `_atomicTKList` first. The SDK headers in deps/ declare neither (rpworld.h only declares sectorTKList and
  worldTKList).
- The SDK object has one declaration our file lacks: `rcsid` (the exe holds baclump.c#1's string). It comes ahead of
  every function, so it moves every symbol alike and doesn't change the pair.
- I rebuilt the whole file in the DWARF's order: the TKLists, extension offsets and clumpModule as initialised statics
  at the top, every function at its DWARF line, and the free-list statics beside their setters. Every other function
  stays at 0 against the SDK object and RpClumpClone stays at 2. A sweep of 0 to 63 declarations ahead of the TKLists
  matches it for 26 to 41: DestroyClumpCamera's bucket has to wrap below atomicTKList's before clumpTKList's does. In the
  original's layout the pair depends on how many declarations the SDK's internal headers put ahead of the file, which
  nothing on disk shows. Not applied.
- 7ffff0: its freed constants are all integer literals, so no file-scope declaration reorders them. The range log has
  image take freed range 10 and height (the 11th tracked symbol) a fresh 19. Reordering the helper's locals doesn't
  help. Height first needs it to be the 3rd or 4th tracked symbol.
- 7c78a0 was SCHEDULING (registers already the original's). A row's two stores had no dependence between them, so the
  higher one went first. Writing the helper's twelve constants through a `RwReal *` stepped per store chains every
  store and gives the original's order in all three loops: it matches (symptom 2026-11-15-0951). The helper is still
  FAKEMATCH #2547.
- 7ff450 (d3d9convrt.c:357) already matches. The line is the comment on how it was matched, so there was nothing to do.
- Kit used: ida/vc6sched/kit's ldhook.py and rnghook.py, installed and then restored in reverse order. Variant scripts
  are in the worktree's build/vs (cf.py compiles a whole variant file against an SDK object, sweep.py pads, reorder.py
  rebuilds baclump.c in the DWARF's order, seg.py splits a C file into its top-level items).
