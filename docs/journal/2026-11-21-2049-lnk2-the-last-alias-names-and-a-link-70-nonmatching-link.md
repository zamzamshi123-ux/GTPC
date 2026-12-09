# 2026-11-21: lnk2, the last names only aliases joined, and a LINK 7.0 non-matching link (#3749)

**Done:**
- lnk's #3745 found 10 references LINK 7.0 couldn't resolve, as they pointed into the middle of another object's data.
  zsrv's #3754 defined six of them (`pWakeFx`, `pWatersplashFx`, `PC_Scratch`, `gTopSphereCastTest`, `aStdAnimDescs`,
  `pMouseDevice`). This does the other four, each with the same bytes:
  - `_bHideStatUpdateMessages` (b6f065) is TheCamera's `m_WideScreenOn` (TheCamera is at b6f028, the member at 0x3d):
    CStats::CheckForStatsMessage and DisplayScriptStatUpdateMessage don't show a message while the widescreen borders
    are on, as Draw.cpp reads it. Stats.cpp already reads Camera.h. ConstructStatLine (55a780) keeps: the declaration
    it loses is TheCamera's reference it gains.
  - `fTrailerAdhesiveMult` (c1cb28) is Trailer.cpp's own copy of handlingMgr.h's `G_fGravity`, which every file that
    reads handlingMgr.h works out at startup into its `.bss` (c1cb18-c1cb2f is Trailer.cpp's six). Android's
    ProcessSuspension has `(0.04f / 10.0f)`, which is its value; PC's code reads the variable, so it names it.
  - `radiosityVertexBuffer` (c5f958) is `TempVertexBuffer.m_2d`, as Android's sprite2d.cpp:138 has it, with Sprite.h
    included after font.h as Android's has it. Taking its declaration out of sprite2d.h (in the precompiled header
    through loadingscreen.h) costs every unit a symbol, which only carctrl.cpp's GenerateOneRandomCar (430050) felt;
    Android's and libGTASA's `CRoadBlocks::GenerateFile` (roadblocks.h:40, no unit defines it), which only carctrl.cpp
    and Init_overlay.cpp of the fragile units read, pays it. Stats.cpp needed the -1 the header gives it.
  - `m_colDiamond` (8d5d88) is the first 4 bytes of asm/data/008d5d88.asm, which nothing named: the file names it now,
    so the reference is a plain definition (`unk_8d5d84 + 4`, the end of skidmarks' block, was the alias's). Defining it
    in specialfx.cpp needs specialfx.h's type changed and the rest of the file folded (docs/data-left.md).
- `tools/link7.py` plain links with 44 weak externals (56 before #3754) and 0 absolute symbols.
- `tools/link7.py --nonmatching` links the non-matching build with LINK: build.py --nonmatching's objects, plain object
  order, nothing placed, no SecuROM pass, and fails if a name would need an absolute symbol. It links with no unresolved
  names. `--check` compares it with ld's non-matching exe of the same objects: 34,561 input sections found in LINK's
  image, by the names their objects define there or, for funclets and static data LINK's map doesn't name, by where
  the pointers to them agree they are.

**Learned:**
- What `--check` still can't explain: 5 bytes of one pointer from specialfx.cpp into weather.cpp's `.data` and 2 of
  weather.cpp's own `.data`, 5 pointers that disagree on where a static section went, and about 100 bytes in LIBCMT and
  LIBCPMT members LINK pulled itself. The rest is counted apart: ld's pointers to asm/'s copies of a file's data, and
  ~800 to config/labels/ names on data blocks the non-matching ld link doesn't place, which land on whatever comes next
  (symptom 2026-11-21-2049): there the LINK exe is the right one.

**Next:**
- The specialfx/weather pointer and the 5 disagreeing ones, then `--check` can be a gate.
- build.py --nonmatching's labels of unplaced data blocks (the symptom).
- The VS.NET 2002 solution's NonMatching configuration (#3739) can run `link7.py --nonmatching`.
