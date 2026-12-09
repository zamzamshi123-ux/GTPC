# 2026-11-24: lnk8, `link7.py --matching`, LIBCMT's 2 bytes, and the `.bss` left (#3736)

**Job:** what lnk7 left before LINK 7.0 can replace GNU ld
([2026-11-24-0230](2026-11-24-0230-lnk7-the-whole-image-end-to-end-under-link-70.md)), in this order: LIBCMT's 2 bytes
at 8370ce, fluff.cpp's and event.cpp's `.bss`, and a real link mode. The maintainer also asked why replay.obj alone
gets LNK4078 under `/DEBUG`.

**Done:**
- *`link7.py --matching`.* This links the real objects with no `--emulate-*` and runs postlink.py's passes as build.py
  runs them on ld's link. That covers the IAT, the delay names, the debug records, the SecuROM pass with the objects'
  folders so link_layout finds the moved functions, the header and the file's end. It does this for both exes,
  build/link7/gta_sa_original.exe (all 204 dual and equivalent functions through the pass) and gta_sa_patched.exe (the
  10 the patch doesn't have). Each is held to its sha256 by build.py's `compare`. It prints `matches` and exits 0 only
  when both are. build.py's two builds place the same functions (`read_placed` with and without the patch are equal),
  so one LINK link serves both. If they ever differ, the mode stops: LINK only has src/'s code for those functions.
  ld stays build.py's link. Today it ends in `doesn't match`: the function order (#3750) moves most of `.text`, and
  the SecuROM pass refuses the functions whose relocations moved.

**Measured** (`link7.py --emulate-order --emulate-copies --compare` on edbad19b8, unchanged by this pull request):
`.text` 97.93% in place, from 8370d0 (mbtoupr.obj). `.rdata`, `.data`, `_rwcseg`, `_TEXT_HA`, `_rwdseg` and `.rsrc`
are 100%. The headers are the original's after the passes, 0 bytes differ. The drift points are fluff.cpp's
`fluffUnreferencedWord` -0x8 (c6e988), asm/'s event.cpp `.bss` -0xc (c8cdbc) and `trapDisplay` +0x10 (c8cde8). The
two `+0x0` rows (MD5Init, `__rxD3D9VertexShaderConstants`) are the first names of their runs.

**Left, with what was found:**
- *LIBCMT's 2 bytes (8370ce).* No input in deps/ explains them:
  - LINK keeps an empty section's alignment. A test link of a 1-aligned object, an OLDNAMES.LIB member (an empty
    `.text` with no alignment bits, which means 16) and another 1-aligned object puts the second at 0x10, not 0x6.
  - That accounts for the original's 6 `cc` after setmode.obj's code (836aea-836af0). `/VERBOSE` shows OLDNAMES's
    `stricmp`..`strupr` members loading there, between LIBCMT's two passes.
  - The second pass loads strlwr, getcwd, chdir, strupr and mbtoupr (for chdir's `__mbctoupper`, which the original's
    chdir calls at 8370d0) in one search. Then come KERNEL32's GetCurrentDirectoryA and SetCurrentDirectoryA thunks,
    which the original has right after mbtoupr.obj (837156), so no other library's member sits between.
  - In LIBCMT, only huge.obj (an empty 4-aligned `.text`) and atlssup.obj (empty, 16) could give the 2 bytes with no
    code. huge.obj's `.data` (`__HUGE`, 8e39b0) is among the first pass's, and nothing asks for atlssup.obj's
    `__tls_array`.
  - mbtoupr.obj's `.text` is 1-aligned in LIBC, LIBCMT and MSVCRT (9466). The other C members are 1-aligned too, and
    the only 4-aligned ones are SEH and setjmp asm. Nothing else defines `__mbctoupper`: not the installer's
    ATLMINCRT.LIB or SDKNAMES.LIB (extracted to scratch), not QuickTime's library. strupr's and mbtoupr's code is
    deps' byte for byte, relocations aside.
  - What would fit is a mbtoupr.obj with a 4- to 16-aligned `.text`, a build of the member that isn't on this
    machine. Nothing was changed for it.
- *event.cpp's `.bss` (asm/'s c8cdbc).* `bss-order.py` under the precompiled header gives MIN, 1_50, 100_3_6, GA,
  G_fGravity, GV. The original has GA, MIN, 1_50, 100_3_6, GV, G_fGravity at c8cdcc-c8cde4, which is crS's order
  without the precompiled header (docs/symptoms/2026-11-21-0831-*). The build has no per-file setting for that, and
  it won't get one. `LastFiveKeyPresses[5]` would fill c8cdb8-c8cdcc. It can't move alone, though: it would be in
  event.obj's one `.bss` section with the constants, which ld places through config/aliases into asm/'s file. So it
  stays as it is.
- *fluff.cpp's 8 bytes (c6e980).* Android's credits.cpp has only `bCreditsGoing` and `CreditsStartTime`, which PC
  has. Its fluff.cpp adds only `CScrollBar::TonightsEvent`, and that would land after `deletingEscalator`. Nothing
  fits, so it stays.
- *LNK4078 on replay.obj* (`multiple '.text' sections found with different attributes (60501820)` and the same for
  `.debug` (42101840)) is `--emulate-copies`' own. unplaced_copies marks `ScaleAllForced`'s COMDAT and its
  associative `.debug$F` `IMAGE_SCN_LNK_REMOVE` (0x800), so their flags differ from the object's other `.text` and
  `.debug$F` (60501020, 42101040). replay.obj's real flags all agree, and a plain link and `--matching` print no
  LNK4078. The original's replay.obj had no copy of `ScaleAllForced`, so its link wouldn't have warned. d3d9raster.c's
  dropped copy has the same flags but gets no warning of its own, so LINK seems to warn once per section name.

**Learned:** LINK keeps the alignment of an empty section, and OLDNAMES.LIB's members have empty `.text` sections
with LINK's default 16, so they pad where they load: between LIBCMT's passes.

**Gates:** see the pull request.
