# A file-scope global moved into its function as a static keeps cl 13's bytes, but needs its own data row

Family: data

**Symptom:** a global PC's code reads from `.data` is a function-local static in libGTASA's DWARF
([11-20-1706](2026-11-20-1706-a-function-local-statics-declaration-line-places-it-and-one-after-a-tests-row-is-inside-that-tests-block.md)),
and after moving it into the function try-func still says 0 failed, but the built exe has zeros where its value was,
or the link stops on an alias.

**Try:** give the static a `config/data` row of its own at its address, and cut the file's covering row short of it.
Under cl 13 a function-local static is a COMDAT of its own, not part of the file's `.data` section
([decompiling.md](../decompiling.md#moving-data-to-source), "A file's own `.data` is one section"), so a blob row
that used to cover it no longer places it: the linker put the moved statics after the file's rows and left 14 bytes of
zeros at 8d3384, 8d3388, 8d3490, 8d3494 and 8d3968 (lds4, #3612). Floater.cpp's row went from 208 to 200 bytes and its
two statics got rows of their own:

```csv
8d32bc,src/Game/Vehicles/Floater.cpp,?fTweakLimitMaxY@@3MA,200,00
8d3384,src/Game/Vehicles/Floater.cpp,?MellowNormal@?8??ProcessBuoyancyBoat@cBuoyancy@@QAE_NPAVCVehicle@@MPAVCVector@@1_N@Z@4MA,4,00
8d3388,src/Game/Vehicles/Floater.cpp,?velCap@?1??AddSplashParticles@cBuoyancy@@AAEXPAVCPhysical@@VCVector@@11E@Z@4MA,4,00
```

Transmission.cpp's (32 to 24) and door.cpp's (32 to 24) the same. IKChain.cpp's `testClampStuff` already had a row of
its own, which was renamed; TaskPlayer.cpp's two needed none, as its `.data` isn't split by rows there. The aliases
follow the decorated names. Every function kept its bytes. The static's decorated name holds its scope's number, so a
block opened ahead of it renames it too
([11-16-2352](2026-11-16-2352-a-new-block-renumbers-a-functions-static-locals-and-only-the-full-link-sees-it.md)):
lds4's new block in `CCamera::StartTransition` moved six later statics from `?DG@`/`?EG@` to `?DJ@`/`?EJ@`, and their
data and alias rows with them. A file-scope type or table moved in the same way is
[11-19-1233](2026-11-19-1233-a-files-enum-or-static-table-moved-into-the-function-the-dwarf-puts-it-in-keeps-cl-13s-bytes.md).

**Where the static's section lands (nol5, #3714).** The link puts a function-local static's own section next to the
file's: after the file's `.data` section, and before its `.bss` section in PedIK's case. So moving a file static into
its function keeps the layout when the original had it there. PedIK.cpp's `bTestMoveNeck` and `TEST_ABS_FOR_HIPS`
had been file statics covered by the file's rows. As function statics:
- `bTestMoveNeck` came out at 8d2354, right after `ms_headInfo`'s 8d22b4 + 160;
- `TEST_ABS_FOR_HIPS` came out at c0afc0, ahead of the file's `.bss`, which now starts at c0afc4.

The exe was the same. The rows were split by hand (config/data/Game/Peds/PedIK.csv:23-26): `ms_headInfo` from 164 to
160 bytes, and the old 32-byte `_TEST_ABS_FOR_HIPS` row became the static's 4 and `_MIN_HORIZONTAL_ACCEL`'s 28. Each
alias was renamed from the file-static form `__local_src_Game_Peds_PedIK__TEST_ABS_FOR_HIPS` to the function static's
`__local_src_Game_Peds_PedIK_?TEST_ABS_FOR_HIPS@?CJ@??PitchForSlope@CPedIK@@QAEXXZ@4_NA`, and the label that pointed
into the old row (`unk_8d2354`) now points at the new one. osw.cpp's `memFuncs` stayed a file static for the same
reason: its function static's section would come ahead of the file's ordered `.data` block (8d6214-8d624c).
