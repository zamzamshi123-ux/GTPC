# 2026-12-03: the SecuROM table holds its own rows (cfg2, #4886)

**Done.** Step 3 of #4886's design, as ruled: the 204 dual and equivalent functions keep their status in
`tools/securom/securom.csv`, which now says everything about each that the pass and report.py need, so neither reads
`config/matched/`, `config/functions.csv` or `rewritten.csv` for them.

- New columns, before what securom.py finds: `status` and `source`/`symbol` (config/matched/'s), `size` (the slot,
  config/functions.csv's), `kind` and `ranges` (rewritten.csv's), `funclets` (`start+size` each, hexadecimal, from
  matched/'s funclet files and functions.csv's sizes; matched/'s `funclet_size` is their sum in all 8 rows that have
  them). securom.py keeps those columns as they are and writes the rest; regenerating gives the same table byte for
  byte.
- securom.py: `candidates()` is the table, `read_rewritten()` and `function_sizes()` read it, `address_of` takes the
  funclets from it. postlink.py's `link_layout` finds each function by the table's symbol and source.
- try-func.py `--dual`/`--equivalent` write the row's first columns (and `--accept` takes a row out) before running
  securom.py, still beside config/matched/'s row until that goes; `securom.stale` also compares the two statuses.
- report.py reads the statuses and funclets from the table, and nothing from config/matched/: whatever the build
  places is matching and complete, so what isn't is asm/'s (HASP4). The draft scoring went, as nothing placed is a
  draft (the fuzzy fields stay, at the matched figure; `--no-fuzzy` is still taken). `build/report.json` (objdiff and
  native) and `--summary` are byte for byte as before, so decompilati.onl's `compact` import is unchanged.

`rewritten.csv` stays as find-rewritten.py's list of all 1,207 functions the crack rewrote, which try-func.py and
dual.py compare with.

**After #4908** (the SecuROM pass in C, which landed first): `tools/securom/securom.c` reads the new table alone (its
header, each row's size, kind and ranges) instead of the old table plus `rewritten.csv` and `config/functions.csv`,
so the Compact build reads one SecuROM file. `securom.py --check-tool` holds it to securom.py's pass as before.
