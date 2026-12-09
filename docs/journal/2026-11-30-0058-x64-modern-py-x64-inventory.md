# 2026-11-30: modern.py --x64, the x64 port's inventory compile (#4421)

**Done:** `tools/modern.py --x64` compiles every file of `src/` with clang 21 for `x86_64-pc-windows-msvc` into
`build/modern-x64/`, defines `GTA_PORT` (the port switch proposed on #4421: no matching build defines it) and turns on
clang's 64-bit warnings (`-Wpointer-to-int-cast`, `-Wint-to-pointer-cast`, `-Wvoid-pointer-to-int-cast`,
`-Wshorten-64-to-32`). Every file's diagnostics go to `build/modern-x64/diagnostics.txt`. Nothing the matching builds
read changes; ide/README.md says how to run it.

**Learned** (470 files, 2026-11-30): 468 compile for x64. The two that don't: osw.cpp's `DialogFunc` returns `BOOL`
where x64's `DLGPROC` returns `INT_PTR`, and rtpng.c's `setjmp`, as VC7's `SETJMP.H` has no x64 `jmp_buf` (a modern
CRT's is needed). Deduplicated by place (a header's warning counted once), the 64-bit warnings are 262 pointer-to-int
casts, 111 int-to-pointer casts and 212 64-to-32 bit narrowings. A dump of clang's record layouts on both targets
(`-Xclang -fdump-record-layouts-simple`) has 1,309 of the 2,545 records the files lay out change size; five of them
are written to save games whole (CRunningScript, CPickup, CPedSaveStructure through CWeapon, CVehicleSaveStructure
through CMatrix, sRadarTrace), the set Android's arm64 build saves through serialise structures
(Arch64Serialize.h). Pools.h's two `__aarch64__` choices of the task and event pools' sizes pick the 32-bit sizes on
x86-64. The plan and the full inventory are on #4421.

**Next:** `u_native`/`s_native` (Android's arch64define.h) for the integers that hold pointers, at no cost to the
matching builds' symbol numbering.
