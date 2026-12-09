# An unused local of a class emits its default constructor's copy, and only the first file in link order keeps it

Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-15.

Family: calls

**Symptom:** an unreferenced copy byte-identical to copies other files emit under different names (404a10, the same 32
bytes as ColAccel's 5b3160 and 5b3180: CRect's `Init` stores of +-1e6), in a file whose code never constructs that class
by default, with the obvious owner's copy placed under the wrong name elsewhere.

**Try:** cl 13 emits an inline constructor's COMDAT for a declared local even when the local is dead and every store is
deleted (no code changes), and the position in the file's run doesn't depend on which function declares it (here after
the CPool<IplDef> template copies, ahead of IsValidSlot). Look for an unused local of that class in libGTASA's DWARF
(Android's text often drops them): LoadIplBoundingBox has `rect` at IplStore.cpp:425, and declaring it emits
`??0CRect@@QAE@XZ` at 404a10. Count copies exe-wide before naming them: only the first file in link order keeps a
COMDAT, so a file after an earlier user (entryexits' AddOne, Entity, Camera all construct a CRect) can't hold it.
ColAccel's `new IplDef[256]` and `new CColDefAccelItem[256]` emit CRect, IplDef and CColDefAccelItem in that order; with
CRect taken by IplStore, its two copies are IplDef's (5b3160) and CColDefAccelItem's (5b3180).
