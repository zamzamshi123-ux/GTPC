# 2026-11-21: lnk3, `link7.py --nonmatching --check` passes, and commons get their room in the non-matching ld link (#3757)

**Done:**
- The 5 bytes and 5 disagreeing pointers `--check` left (#3756) were the check's, not either exe's: ld's and LINK's
  pointers each go where their link put what they name.
  - specialfx.cpp's 3 bytes: `CMirrors::BeforeConstructRenderList` (726df0) loops over `Screens8Track` from +0x20 to
    0x20 past its end (`cmp esi, 8d5e58` in the original). ld links asm/'s copy (alias `unk_8d5dd4 + 4`, in
    asm/data/008d5d88, docs/data-left.md), LINK specialfx.cpp's own, and the loop's end is past the end of asm/'s
    block, where the copy test didn't look. It now goes by the pointer's relocation in the readied object: a pointer
    to a name ld has in asm/'s data is a copy, whatever the offset.
  - weather.cpp's 2 bytes: `CWeather::Update` reads `DyingDown[VarIndex]` as `DyingDown - 4` indexed (`fmuls
    8d5ff4[eax*4]`), which is the start of `rainAlphaMult`'s section; that was its only vote, so the check put
    `rainAlphaMult` 4 bytes off in LINK's image and read 0 for its 1.0f.
  - The 5 pointers: `GangAttackWithCops - 7` (Gangs.cpp, indexed by ped type 7-16) lands in EmergencyPed.cpp's `.bss`
    (2), Automobile.cpp's loop end past a 12-byte array is the next section's start (1), and HASP4's
    `mov eax, [c7118f]; mov eax, [eax]` had the bytes between the two read as a pointer into D3DX's data (2, counted
    among the library lines).
  - The fixes are link7.py's: a section only pointers place goes where most of its bytes are LINK's, of the shifts its
    pointers and its neighbours give (then the most voted); a losing vote is only a disagreement if no section near
    it has that shift; and a run of differing bytes is first tried as a pointer that moved with its target, at every
    alignment, before the weaker explanations.
- The labels bug: the empty blocks were all commons (config/data/ rows of a C global with no value). build.py gave a
  common's room as size × `padded`, 0 in the non-matching link, so `unk_c9bf44` (`_RwD3D9DeviceCaps + 0x44`) and the
  other 835 fell on bapipe.c's `.bss` and the like. It's the row's size in both links now (the matching link's script
  is the same). link7.py reads the rooms from ld's map (`__placed_x = .` then `. = __placed_x + n`) as sections, so
  pointers into them are checked as the rest; 0 point where ld put nothing, and `--check` fails if any do.
- `--check` exits 0: 34,561 sections found, 0 bytes of the game's, RenderWare's or asm/'s objects differ, 0 pointers
  disagree, 0 orphans; 105 bytes in LIBCMT/LIBCPMT members LINK pulled itself are reported apart, as before.
- It's in docs/workflow.md's checks, the skill's verify list and CONTRIBUTING.md.

**Next:**
- #3739's NonMatching configuration can run `link7.py --nonmatching` and trust its exe.
