# 2026-11-12: The closest drafts in FrontEnd, Renderer, Pipes and RenderWare, worked in depth (na8)

**Done:** measured every draft in Game/FrontEnd, Game/Renderer, Game/Pipes and RenderWare outside driver/ with
`try-func.py --flags /DNONMATCHING`. The closest unclaimed six: `CCheckpoints::Update` (7229c0, 2 bytes),
`CMenuManager::AdditionalOptionInput` (5773d0, 4), `RpClumpClone` (749f70, 4), `RwFreeListForAllUsed` (801e90, 8),
`FrameSyncHierarchyRecurseNoLTM` (809780, 17) and `MatrixInvertGeneric` (7f2160, 18). StencilShadows.cpp's
`sub_70fa70` already compares clean as a draft, but the file is zyqvolt's (#300). None matched.

**Learned:** two mechanisms, each pinned in a scratch model (symptoms 2026-11-12-1543-*):
- cl 13 orders a commutative x87 add's two memory operands by a count over the whole function, with a period of 4:
  distinct stores count one each wherever they are, even after the loop, and calls and reads don't. Update's and
  AdditionalOptionInput's last bytes are this. No form of Update's three adds gives the original's mix of orders; three
  stores after the loop or two selects in place of if/elses do, which says the original's difference is elsewhere in
  the function and compiles the same.
- VC6 orders the reloads where a loop's exits join by the statements of an inlined callback's error arm: RWERROR's
  shape gives RpClumpClone's draft order, a plain call or RWERROR's stores the other way round the original's.

**Decided:** no brackets, pads or select forms committed: each would be a FAKEMATCH with nothing in the asm or
Android's source behind it. The drafts' comments say what was tried; `RwFreeListForAllUsed` and `MatrixInvertGeneric`
were read but not changed, as their notes already cover ~250 and a per-product search of forms.

**Next:** for Update, compare the function's statements with the original's for a form that changes the count without
changing the code (the if/elses' two stores are the original's, as it reloads after them). For RpClumpClone, a form of
`RpAtomicDestroy` or the callback's error arm with the same code.
