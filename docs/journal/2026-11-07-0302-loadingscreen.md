# 2026-11-07: CLoadingScreen from source (#187)

**Done**: 17 of the 18 CLoadingScreen functions match. `GetClockTime` is a draft: its inlined copies match, and only the standalone
copy loads `bRealTime` on the other side of an `fmul`.

**Learned**: PC's loading screen has seven splashes, shuffled from fifteen, the first always `title_pc_US`. It has no chunk count
to set, and `DoPCScreenChange` takes one argument. The labels `m_bPaused` and `m_bWantToPause` are swapped: Android's order and
`Continue` both say so. `RsTimer` is unsigned, which is where the `fadd 4294967296.0` in each inlined `GetClockTime` comes from.

**Decided**: `sub_590de0`, `j_nullsub_81`, `sub_590e00` and `j_nullsub_19_1` stay in asm and in the issue's list. They're
`FurnitureGroup_c` and `FurnitureEntity_c`'s implicit constructors and destructors, so they belong with FurnitureManager.cpp (#188).

**Next**: `GetClockTime`'s standalone copy.
