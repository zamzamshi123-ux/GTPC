# 2026-11-09: CEntryExitManager's eight crack-only drafts as equivalent (#28)

**Done:** `ResetAreaCodeForVisibleObjects`, `SetEntryExitFlag`, `SetEntryExitFlagWithIndex`, `PostEntryExitsCreation`,
`EnableBurglaryHouses`, `DeleteOne`, `Shutdown` and `ShutdownForRestart` are recorded with `--equivalent`. Each was a
draft differing only in a pool flag read's SIB byte, loop padding or junk after the `ret`, in functions the crack moved.
Source unchanged but for leaving `NONMATCHING` and the comments.

**Left:** `CEntryExit::GenerateAmbientPeds` (a real scheduling difference), `TransitionFinished`, `EntryExitPool__atIndex`
(Android's inline `GetEntryExit`, whose only callers are script switches still in asm) and the three unreferenced subs.
