# 2026-12-02: LINK's matching link from a checked-in response file (lk3, #4816)

Part of #3736 (lk2's inventory, items 2 and 3): the matching build should need no CSVs or Python scripts beyond the
original's tools (user, 2026-12-02). LINK's link took its object order from build.py's ld script (`build.py --link7`)
or ld's map (`link7.py --matching`, and `--compiled`, VS.NET 2002's link step), worked out from config/matched.

**Done:**
- **`link/gta_sa.rsp`**: the command line LINK got (build/link7/link.rsp), checked in with every path from
  build/link7/, LINK's working folder: the flags, 520-odd inputs in the original's order, the libraries in
  `LIBRARY_ORDER`'s order with rwcore.lib twice (`archives\again\`), `/DEBUG` with the 80-character `/PDBALTPATH`,
  `/LIBPATH:crt`. libjpeg's objects are `libjpeg\<member>.obj` (no index prefix).
- **`link/weak/*.asm`**: the 9 weak externals as ML's `ALIAS` with an `EXTERNDEF` of each target (no `.model`, so
  ML writes no empty `.text`/`.data`): the same weak externals, search-alias (3), as `write_weak`'s. One file per
  object that first asks, given right after it, as `placed_aliases` placed them.
- **`link7.link_response`** links from it (`--matching`, `--matching --compiled`, `build.py --link7`).
  `response_objects` makes first what tools still make of what it names: RenderWare's archives and libjpeg (#4817),
  the LIBCMT copy (#4818), ML's objects of link/weak/. `--compiled` swaps `..\src\<stem>.obj` for the IDE's objects.
  `--matching --only-link` (the IDE's link step) needs no ld map; ide.py only asks for it for NormalX32.
- **`--check-response`** (gate-only while ld exists, also run by `--nonmatching --check`) derives both the old way
  into build/link7/derived/ and fails if they differ; `--write-response` writes them.

**Measured:** `link7.py --matching` gives the same compact and normal exes as before, byte for byte (f266d2df...,
1f6afc80..., 206 bytes from the compact exe as on main), also with config/matched, labels, data, aliases,
functions.csv, link.txt, build/gta_sa.ld and build/obj/gta_sa.map moved away; `--compiled build/src` gives the same.
9 weak externals, 0 absolute symbols, as before.
