# 2026-11-23: dat3, specialfx.cpp's `.data` from source, and every asm data file left checked again (#2746)

**Asked:** move as much of asm/'s data, rdata and bss into source as the evidence allows. Look at each file's blocker
again with today's methods: GUID runs under INITGUID, header-constant-only objects, and backed count payments.

**Done:**
- **specialfx.cpp `.data` (8d5d88-8d5e44, 0xbc):** specialfx.h declares `C3dMarkers::m_colDiamond` as an `RwRGBA`
  (PC's form, with the RV note WaterLevel.h's colours have; Android's is a CRGBA, its specialfx.h:266). specialfx.cpp
  defines it first, `= {255, 255, 255, 255}`, and Screens8Track now comes after TrafficLightIndices, as in Android's
  file (its specialfx.cpp:61, :964-966, :2286, :2616). cl 13 then emits the file's `.data` as the original's 0xbc bytes.
  dat14's leftover zero at 8d5dd4 is cl's padding ahead of Screens8Track, which it puts on 8. The type change adds no
  declaration, so no count window moves, and try-func --all agrees. The one reader, `a = m_colDiamond.alpha`, compiles
  the same either way. The five aliases into the block (TrafficLights\*, Screens8Track, MirrorIndex) went. The compiled
  names resolve directly now, and no asm used the block's labels.
- **asm/data/008a6161.asm:** pay12's #3786 placed `CTheScripts::m_nMenuIndex` with a config/data row, which replaces the
  file, but the file stayed in asm/. It's removed, and the build is the same.

**Counts:**
- asm/ data: `.data` 0x2da in 8 files to 0x217 in 6 (0x7 of the 0x2da was the unused 8a6161 file); `.rdata` 0x3af in 14
  and `.bss` 0xb8 in 3, unchanged.
- `link7.py --compare` (with lnk4's #3894 version), origin/main 0fd9dd462 / after:
  - by input section group: `.rdata` 274 of 335 / 274 of 335. `.data` 216 of 218 (3 objects with symbols displaced) /
    216 of 217 (1). `.bss` 239 of 241 / 239 of 241;
  - by output section: 0004 243 of 352 (23 at the original's address) / 243 of 351 (24). `.data`'s equal bytes go from
    98.75% to 98.82%, as LINK's `.data` is 0xc0 shorter: it no longer holds asm/'s copy of the block next to
    specialfx.cpp's own, or the unused 8a6161 file.

**Checked again and left** (each in docs/data-left.md's dat3 table):
- GUID_NULL (859150): no SDK header defines it as data. The one all-zero `DEFINE_GUID` there is diskguid.h's, and it comes
  with five more GUIDs that the exe doesn't have there.
- event.cpp's 16 bytes (c8cdbc): Android's only global there, `LastFiveKeyPresses[5]`, is 20 bytes. Tried in the tree,
  it came first but left the header constants in our order. Reverted.
- c73c64: no libGTASA unit sorts between mblur.cpp and occlusion.cpp.
- The COLMISSION\* copies: Android's text backs the reads, but the +4 in the precompiled header needs a payment next to
  it, and fmc's open #3891 is changing the same place in specialfx.h. header-pool.py's backed pool for specialfx.h,
  once CLightFx is in: CLightFxs' home (32), `C3dMarkers::m_colDiamondMat` (2), and CMirrors' RenderMirrorBuffer/1,
  RenderReflBuffer/1, RenderReflections and reflBuffer (7). That's 41 with the four colours' 4, so 64 needs 19 more
  from a header next to specialfx.h in the precompiled header's order (fmc's 2026-11-23-0600).
- CDecisionMakerTypes (c0afe0) and event.cpp's header constants (c8cdcc): crS's 2026-11-21-0831 already has both.
  One needs PedIntelligence.h in the precompiled header. The other needs event.cpp built without it.
- The movie tool, TaskAttack's 0.0225 and PedFight's tables: no new evidence.

**Learned:** a zero gap in a file's `.data` that no definition gives can be alignment. It shows only once everything
ahead of it is defined, here the header-blocked m_colDiamond
([symptom](../symptoms/2026-11-23-0456-a-zero-gap-in-a-files-data-can-be-cls-padding-ahead-of-an-8-aligned-array-once-everything-ahead-is-defined.md)).
data-rows.py places a file's own section only from a matching build. The renamed symbol (`...2URwRGBA@@A`) left the
build unlinkable until a temporary alias to the asm's old name was added. That alias went once the row was written.

**Gates:** build.py `matches`, original 23343eaae1b8ec10, patched equal to config/gta_sa_patched.sha256, try-func --all
0 failed, --nonmatching --link-only built, check-relocation 0 bytes unexplained, link7.py --nonmatching --check exit 0,
gen-ide.py --check 0, check-build-tools.py 0 problems.
