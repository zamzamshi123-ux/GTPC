# 2026-11-22: symptoms from the rsw7, aud25, fin, icl, lds14 and ool passes (doc28)

**Done:** wrote up the rules from rsw7 #3836, aud25 #3837 (the part doc27 didn't take), fin #3838, icl #3839, lds14
#3845 and ool #3846 that no symptoms file had yet. I worked on origin/main e157a57f5 with #3846's branch merged in,
since its notes are cited. I checked the claims against that tree (the forms and RV notes cited), config/matched's
rows, PC's exe and libGTASA's DWARF dump. In PC's exe, 6b5a10 calls 4afcf0 twice and 6be310 never, 53d7a0, 6a8c00 and
736a50 make no call to 7170c0, and 53f2d0 makes none to 53f220. nol5's dump has 82,661 inlined records, all with
`DW_AT_call_line` and none with `DW_AT_call_column`.

New files:

- locals: [a constructor costs a call only outside its own unit](../symptoms/2026-11-22-2235-a-constructor-costs-a-call-only-outside-its-own-unit-and-config-matcheds-ctor-rows-include-header-inline-copies.md).
  It has aud25's and ool's rules in one place: COMDAT copies in config/matched's constructor rows, CRGBA's inline
  default constructor, the per-unit rule (GetMouseSetUp, and EditCodesForControls' GetPad), and scanning by type. It
  also covers ool's eleven notes and the other-direction check. 11-22-1800 now links to it and says the same about
  inline constructors, so the two agree.
- tools: [libGTASA's inlined-call lines place statements line-diff can't](../symptoms/2026-11-22-2235-libgtasas-inlined-call-lines-place-statements-line-diff-cant-and-icls-kit-compares-them-for-every-function.md).
  It covers icl's kit, what each script does, its output paths and the kinds of mismatch, with counts.

Extended rather than duplicated:

- 11-20-0710 (call lines): icl's rule that cl gives the same bytes when the declaration moves down to its initialiser,
  even past a statement or an early return, with cites. Also lds14's AddOne.
- 11-20-2154 (for-init block): fin's two rules (a counter declared ahead of another local isn't a for-init, and the
  2-against-3 line gap from declaration to block), and the AllocateTasks bound lead.
- 11-20-1531 (the `&&` split): rsw7's CTheScripts::Process, where a landed `&&` exposes the first operand's spelling.
- 11-16-2239 (rows show an early return): lds14's rule that a test at the function's depth marks an early exit
  (AddOne landed, AffectsPed a lead).
- 11-22-2018 (chain rows): lds14's UseEntryExit split, and its DEGTORAD-like single column.

**Learned:** ool's per-unit rule also explains aud25's EditCodesForControls finding. GetPad is defined in Pad.cpp, so
PC makes no call there, and aud25 had to find the real reason (the movzx per key). 11-19-2311 already said libGTASA has
no call column, so the new tools file gives the count and links to it rather than stating it again.

**Decided:** rsw7's Python 3.14 forkserver note (workers re-import `__main__` with the parent's changed `sys.argv`) is
about a kit, not the game or the repo's tools, so it stays in rsw7's result, as nol9's kit fix did for doc27. lds14's
and rsw7's spacing-only leads aren't rules and stay in their result files.

**Next:** icl's `anchor` leads (carai's one-line `if (...) SetStatus(...)`), the loop-form `T p = GetHeadPtr();`
splices, AffectsPed's restructure, and fin's unrolled-loop and header-inline counters.
