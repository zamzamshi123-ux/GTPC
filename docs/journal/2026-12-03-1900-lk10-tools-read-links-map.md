# 2026-12-03: the tools read LINK's own map; the response file is the order's source of truth (#4869, first of two)

**Done:** every reader of the script's layout map (build/obj/gta_sa.map) that the build and the gates use now reads
LINK's own /MAP of the matching link, build/link7/gta_sa.map, through the new `tools/linkmap.py`. The order a link
takes comes from the checked-in response file:
- `linksymbols.py` (the compact and normal exes' symbols files) and `export-symbols.py`'s check: config/'s names
  first, checked against LINK's map (a name is fine at any address the map has it at, public or static: Entity.cpp
  and Vehicle.cpp each have a static `SetCompAlphaCB`), then LINK's other publics, one name per address. The names
  build.py's script used to *set* are left out, as the layout map listed them only as assignments: config/aliases/'s
  uncontested names, config/labels/'s labels, the libraries' labels (`linksymbols.script_names`). So are LINK's own
  delay-load names (`__tailMerge_*`, `__sz_*`, `__NULL_DELAY_IMPORT_DESCRIPTOR`, `\177*_NULL_THUNK_DATA_DL[ABN]`).
  build/gta_sa.symbols.txt and gta_sa_normal.symbols.txt are byte for byte what origin/main's linksymbols.py writes
  from the layout map of the same build, 24,926 lines each. The 2,394 real data names this leaves out are #4873's.
- `try-func.py`'s labels: LINK's publics and statics as the objects name them (no underscore to guess back), plus
  config/labels/' labels by their slot's base, for the accept path's alias rows. `try-func.py --all` 0 failed.
- `bss-order.py`'s original addresses: LINK's publics, and the file's own statics by its object (a RenderWare member
  is `<archive>:<stem>.obj`, `linkmap.stem`).
- `link7.py --nonmatching` (and `build.py --nonmatching`): `link_nonmatching` is `link_response(name="nonmatching")`
  with the non-matching build's objects of cl's in place of the matching ones, in RenderWare's archives too, and a
  mod's new files after every object. Nothing of the layout map is read.
- `modernlink.py`: the objects in the response file's order, each RenderWare archive's members where it first comes
  (`link7.response_layout`), and aliases_for's names from LINK's map plus config/labels/ and config/aliases/
  (`link7.reference_names`). Not run here (no clang objects in the worktree); `response_layout` gives 537 objects
  (470 cl, 61 library members, 3 of src/'s .asm, HASP4's two asm objects, the resources).
- `link7.py --check-response` no longer links. `config_order` derives the order of the objects on LINK's command line
  from config/ alone: each object's first function of its own in config/matched/ (cl's objects say which functions
  are inline copies: COMDAT selection 2), else after the object whose matched, data or library contributions come
  just before its own in an output section. That's object_order's rule, fed from config/ instead of the layout map's
  input sections. link/lib/ is derived from config/archives.csv as before. It fails where the checked-in files differ, or where
  config/ places nothing of a file of src/. Measured: the same 413 objects in the same order as the layout map's
  object_order gave (`build/link7/objects.txt` before this), in about 2 s rather than a link. Swapping two of the
  response file's objects, or dropping one, fails it with the diff.
- `build.py`, `link7.py --matching`: a compact exe that doesn't match now also prints, after its differing bytes, the
  first functions and data of config/ that LINK's map has at another address, and the first file of src/ with one
  (`build.moved_rows`): where an order or a size went wrong first.

**Decided:** link/gta_sa.rsp is the order's source of truth, as it's what LINK links by and the build's match proves
it. config/ is the independent account `--check-response` holds it to. `--write-response` writes the objects' order
from config/ and link/lib/ from config/archives.csv after a change on purpose, such as a new file of src/ with its rows.
The response file's flags and libraries are its own (nothing in config/ says them), and link/weak/ (empty) is kept as
it is.

**Not yet:** build.py still writes the script, the layout map, thunks.py's object and imports.py's table objects, for
data-coverage.py, data-map.py and link7.py's measurement (`--emulate-order`, `--compare`...) only. The second step
removes them, those five data tools and the measurement.

**Gates** (each alone, on this tree, after merging origin/main at 9ec18e655): build.py `matches`; build/gta_sa.exe and
gta_sa_original.exe 23343eaae1b8ec10...; try-func.py --all 0 failed; build.py --nonmatching --link-only built;
check-relocation.py 0 bytes differ; link7.py --check-response exit 0; count-windows.py --check; gen-ide.py --check;
check-build-tools.py 0 problems (linkmap.py in "The build").
