# 2026-12-03: build.py's linker script and its writers removed (#4869, second of two)

**Done:** with every tool on LINK's own map and the order from link/gta_sa.rsp (#4874), nothing read the layout map,
so it and everything only the script needed went:
- `tools/build.py`: no script, no build/obj/gta_sa.map, no readied objects. Gone: `write_script`, `script_lines`,
  `ready_object`, `placement`, `slot_ends`, `quoted`, `contested_aliases`, `section_name`/`funclet_name`/
  `data_section_name`, `LINKER_WRITTEN`, `SECTIONS`, `DISCARDED`, `COMMON_ROWS`, `SCRIPT`, `THUNK_OBJECT`,
  `REFERENCE_LINK`, and cvtres's resource object (LINK links rc.exe's .res). `compile_placed` compiles what config/
  places, and `asm_files()` is every file of asm/ but asm/securom/: HASP4's code (00401000_MD5Init) and the data at
  c9e000. LINK places both by the response file (`..\obj\00c9e000_unk_c9e000.obj`, the .res, then
  `..\obj\00401000_MD5Init.obj`, ahead of cl's objects), and `link7.py --check-response` derives those places from
  their addresses (`link7.linked_asm`), as it does cl's objects' from config/.
- `tools/link7.py`: `write_layout`, `script_reference`, `reference_map`, `ld_inputs`, and the measurement mode with all
  of its helpers (`--emulate-order`, `--emulate-copies`, `--order-file`, `--objects`, `--compare`: `link`,
  `object_order`, `permute`, `raw_object`, `compare`, `section_drift`, `drift_points`, `whole_file`, `residue`,
  `copy_order`, `source_order`, `data_layout`...). It measured LINK's link against the script's layout, which was moot
  once LINK's link matched from the sources' order. A build that doesn't match gets `build.moved_rows` instead
  (#4874). link7.py is `--matching`, `--nonmatching`, `--check-response` and `--write-response`.
- `tools/thunks.py`: only `read()` of config/import-thunks.csv is left, which report.py counts as done (it moved from
  "The build" to "The project's upkeep"). `tools/imports.py`: no table objects (`coff`, `members`); `iat()` and
  `delay_names()` stay for postlink.py's data, and `--check` reads the compact exe itself.
  `tools/libraries.py`: no `write`/`ready`/`save` (the readied library members), only the rows and the library files.
- `tools/try-func.py`: `--accept`, `--equivalent`, `--dual` and `--draft` write only config/matched/ (and take the asm
  away). config/aliases/ and config/labels/ rows were the script's (`alias_label`, `draft_constants`,
  `cause_of_change` went); its labels are LINK's map's names alone.
- `tools/securom.py`'s trial compiles with `build.compile_placed` (it called `write_script` for the compiles).
- Retired, as they placed asm/'s data into config/ for the script and read its readied objects through its map:
  data-coverage.py, data-map.py, data-rows.py, library-rows.py, library-data.py. bss-order.py took asm/'s data labels
  from library-data.py (none were left). It now takes the other files' globals among the file's own from LINK's map.

**config/ from now on:** matched/ and data/ say what's compiled from src/ and where the original has it: try-func.py,
securom.py, report.py, export-symbols.py's names, the symbols files' first names, `--check-response`'s order and
`build.moved_rows`. libraries/ says where library code and data are: try-func.py, report.py, export-symbols.py,
check-relocation.py's import tables, `--check-response`'s place for libjpeg's objects, and labels() for the names the
symbols files leave out. aliases/ and labels/ are read only for the names linksymbols.py leaves out of the symbols
files (#4873, after which they can go) and modernlink.py's `/ALTERNATENAME`s; nothing writes them.
import-thunks.csv is report.py's, link.txt is report.py's and gen-units.py's, and import-tables.csv and
libraries/imports-padding.csv are postlink.py's (config/postlink/).

**check-relocation.py was blind past .rdata's IAT.** It took the import tables' ends from the next file of asm/, and
its code ranges from asm/'s text files. Since the data left asm/, that was HASP4's two files: everything from the IAT
at 858000 to `_TEXT_HA` was skipped as the linker's, and .text was decoded as one run from 401000. Both now come from
config/: each table runs to the next function, datum or library row (858000-85839c, the directory, lookups and names
to 8a4000), and each function of config/functions.csv is decoded on its own. That found 4 bytes the check couldn't
explain, all in SecuROM's tails (config/securom.csv's tail column: 40f120, 44d520, 44e1a0, 474750), the compact
exe's own jumps back into the original's layout, which the pass copies from asm/securom/. Those are left out like the
import tables. The address-like values that didn't move, a report to read by hand and not a failure, went from 7 to
174 (integers and flags like 0x800000).

**Measured:** build.py `matches` from a build/ with the old script outputs deleted (gta_sa.ld, build/obj/gta_sa.map,
import-thunks.obj, the readied objects, build/obj/libraries/, gta_sa.res.obj). build/gta_sa.symbols.txt is byte for
byte what origin/main's linksymbols.py wrote from the layout map before.
