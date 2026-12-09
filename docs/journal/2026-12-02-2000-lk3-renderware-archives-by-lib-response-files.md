# 2026-12-02: RenderWare's archives by LIB.EXE from checked-in response files (lk3, #4817, first part)

Part of #3736 (lk2's inventory, items 4 and 5), on #4816's link/gta_sa.rsp. LINK's matching link built RenderWare's
13 archives with archives.py from config/archives.csv at every link.

**Done:**
- **link/lib/<archive>.rsp**, 14 files: LIB.EXE's command line for each archive, run from build/link7/ as LINK is:
  `/OUT:archives\<archive>.lib`, an archive taken whole first (rpworld: d3dx9.lib, rwcore: d3d9.lib), then the
  members in config/archives.csv's order, last first (LIB writes its objects reversed): cl's objects
  (`..\src\<stem>.obj`), ML's of src/'s .asm files (`asm\<stem>.obj`) and libpng's and zlib's (`libpng\png.obj`).
  `rwcore-again.rsp` makes rwcore.lib's second copy, `archives\again\rwcore.lib`, which LINK searches as another path.
- `link7.response_objects` runs them (with `--compiled`, the IDE's objects in place of `..\src\`), and no longer
  calls archives.py. `--check-response` derives link/lib/ from config/archives.csv as well; `--write-response`
  writes it.

**Measured:** a member is named by its path now, not archives.py's bare name; LINK's compact and normal exes are the
same bytes as before (f266d2df..., 1f6afc80...), also with `--compiled build/src`.

**Left (needs a ruling):** libjpeg's, libpng's and zlib's objects are still libsource.py's, because their game changes
are diffs (thirdparty/patches/*/*.patch) applied in memory, which neither NMAKE nor any of the original's tools can
apply. Makefile rules need the patched files on disk: either full patched copies of the 7 .c and 2 .h files committed
next to the diffs (thirdparty/ stays upstream's), or keeping libsource.py's patch step as a preparation step. Asked
on #4817.

**Rebased onto main by lk4 (after #4826):** cherry-picked unchanged, plus one fix main needed: #4837 quoted the CRT's
`/LIBPATH`, and `derive_response` took the quote for the drive letter (`/LIBPATH:..\..\:\home\...`), so
`--check-response` and `--nonmatching --check` failed on main; it strips the quotes now. LINK's compact and normal
exes are main's bytes (f82681eb..., 5c577cad...), and its report is main's.
