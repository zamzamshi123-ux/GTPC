# 2026-12-03: securom.py's trial link is LINK's (#4478, first of three)

**Done:** the first of lk5's three steps for retiring GNU ld (#4478's plan comment).
- `tools/securom.py`: `generate()` no longer links through `build.link(..., "securom")` (ld, by build.py's script). It
  compiles the sources into its own folder (`build.link_with_ld(..., name="securom", run=False)`, which only
  compiles and writes a script of its own), links them by LINK from link/gta_sa.rsp as
  `build/link7/gta_sa_securom.exe`, runs postlink.py's passes but the SecuROM one for the headers, and takes where
  each dual or equivalent function is and how much of it is cl's code from LINK's map and those objects
  (`postlink.link_layout`), as the pass in build.py does. A function LINK's map doesn't have, or has elsewhere than its
  address, is refused with that reason. The final `apply()` gets those sizes, so it reads no ld map.
- `tools/link7.py`: `link_response(compiled_folder, name, edit)`. A named link writes `gta_sa_<name>.exe`, its map,
  PDB (`named_flags`, which `NONMATCHING_FLAGS` now is too), response file and log, so build.py's link stays; `edit`
  lets a caller change the response file's lines (check-relocation.py's padding, next).
- Measured: `securom.py` writes the same config/securom.csv and asm/securom/ as on main (204 of 204, 29 with
  sequences, 71 with tails, 439 bytes in 85 files) in 17 s with a warm cache. The only other file it rewrote was
  asm/securom/00409a90.asm's comment line, already stale on main from the IsTxdUsedByRequestedModels rename, left out.

**Next:** check-relocation.py's moved link by LINK (padding objects in a copy of link/gta_sa.rsp), then removing
ld's link, `--ld`, and what only it needs.
