# 2026-11-14: libGTASA's line table against the RW drafts (rwline)

**Done.** Of the 17 RW drafts with an Android symbol (W8's 22 less the five already matched), read libGTASA's rows
and DWARF locals for the ten closest by triage.txt and checked each difference under VC6 against the SDK objects. Three match from the
rows (FrameSyncHierarchyRecurseNoLTM 809780, HeapFreeBlocksNewEntry 8099f0, _rpWorldPipelineOpen 75e310); notes went
into ImageResampleGetSpan, RpGeometryCreate, RpClumpClone, RpSkinCreate, PlaneSectorStreamRead and
RpTriStripMeshTunnel.

**Learned.**
- A whole PC RW file compiles under r15c as C++ with the NDK r15c sysroot and deps/rw36's headers, so our draft's rows
  can be diffed against the original's column by column (helpers/rwline/fn.sh). Rows that agree in column but not line
  are only wrapping; a different column on the same statement is a different spelling (a macro, a bracket, a `!` toggle).
- All three matches had statements that were right but missing a shape (a guard test, a flag, a do-while): VC6's
  allocator saw different blocks and weights. Earlier passes had tried "Android's form" from the Android decompilation,
  whose statements aren't the original's spelling; the rows are.
- Not every Android function is the PC revision: _rwFreeListAllocReal, SkinCreate, PlaneSectorStreamRead and
  RpTriStripMeshTunnel's loop differ in code, and _rpTriStripTunnelEdges' toggle makes VC6 inline more.

**Next.** RxLockedPipeUnlock (805f40), _rxChaseDependencies (80f0d0), _rwStringStreamFindAndRead (80a510),
MatFXMaterialCopy (810d20), RwImageResample (80c600) and RpClumpStreamRead (74b420) got only the column diff (fn.sh
prints dozens of differing runs each); BuildMeshGenerateExhaustiveTriStrip (75a960) wasn't read.
