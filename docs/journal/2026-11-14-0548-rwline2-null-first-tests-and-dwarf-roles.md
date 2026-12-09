# 2026-11-14: libGTASA's DWARF and columns on eleven RW drafts (rwline2)

**Done.** Seven RW drafts match against the SDK objects and the exe: _rwStringStreamFindAndRead (80a510),
ImageResampleGetSpan (80ca20), RwImageResample (80c600), MatFXMaterialCopy (810d20), RpClumpStreamRead (74b420),
BuildMeshGenerateExhaustiveTriStrip (75a960) and RpSkinCreate (7c75b0). Notes on RxLockedPipeUnlock (805f40),
_rxChaseDependencies (80f0d0), RpGeometryCreate (74ca90) and RpClumpClone (749f70).

**Learned.**
- Three drafts kept a test of an inlined pointer that is a local's address (`lea; test`), which VC6 folds for every
  spelling but `NULL != p` (symptom 0548-null-first). The old notes on 7c75b0 and 74b420 had named the same unknown.
- The DWARF's location lists and locals Android's text drops (`valid`, `startTrisUsed`, nScale holding nArea's value)
  gave three more; column fits as continuation lines gave 75a960's score.
- An inlined helper's RWERROR blocks never share a stack slot with each other under VC6, the caller's do (scratch);
  805f40's original shares one, which writing PipelineUnlockTopSort's body in place reproduces (211 -> 98), so the PC
  revision may have had it written in the function. Not kept.

**Next.** 805f40 from that lead (cross-jump of the entry point error, the zero register, the outputs loop's arms);
74ca90's numVerts range (libGTASA's revision masks the flags differently); other drafts with an unfolded `lea; test` of
a local (none left among the RW drafts by a quick scan of the SDK objects).
