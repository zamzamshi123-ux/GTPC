# 2026-12-03: the patcher's data is hand-kept (cfg2, #4886)

**Done.** Step (g) of #4886's design, as ruled: `config/import-tables.csv` retired with what only it fed.

- Gone: `config/import-tables.csv`, `config/libraries/imports-padding.csv`, `tools/imports.py` (it wrote the import
  tables from them, for `--regenerate` and the Python IAT check), `tools/iat.py`, `tools/fix-pe-header.py`, and
  postlink.py's Python passes (`delay_names`, `debug_records`, `truncate`, the header), `data_files`,
  `--regenerate`, `--check` (the patcher held to the Python passes) and `--keep-going`.
- `tools/postlink/iat.txt` and `delay-names.txt` are hand-kept now; their headers say how they were made. The build
  reads only them and `pe-header.bin`, as before.
- check-relocation.py's moved link ran the Python passes without the header. The patcher takes `/noheader` now (a
  fourth argument: the link keeps its own headers and length), and `postlink.run(header=False)` runs it so, then the
  SecuROM pass on the link's own section table, as before.
- modernlink.py keeps the import libraries' list (`IMPORT_LIBRARIES`, imports.py's `LIBRARIES`), and check-relocation.py
  names config/libraries/imports-data.csv's table rows itself.
