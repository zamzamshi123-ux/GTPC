# 2026-12-04: config/matched/ and config/data/ retired, and gate 6 with them (cfg2, #4886)

**Done.** Steps (d), (f) and the rest of (e) of #4886's design, as ruled ("yes, as designed", 2026-12-03).

- **build.py** compiles every unit of the canonical projects' Matching (`unit_sources()`, #4888) with nothing defined
  for drafts: `read_rows`, `read_placed`, `read_data`, `data_sources`, `draft_compile`, `moved_rows` and the SecuROM
  table's staleness check against config/matched/ went. On a mismatch, compare still names the function of
  config/functions.csv at each differing offset.
- **try-func.py** compares what the matching link places: per source, each function of LINK's map from that file's
  object at its address, one name an address (`placed.by_address`), the slot and funclets from the link's PDB and
  build.py's objects (`tools/placed.py`), the status from tools/securom/securom.csv. `--all` compares exactly the
  18,645 addresses config/matched/ had, 0 failed. `--accept` and `--draft` went (they say why if given);
  `--equivalent`/`--dual` write the table's row; `--symbol` defaults to the map's name at the address. A function the
  last build's map doesn't place (added or renamed) is listed.
- **link7.py**: `--check-response`/`--write-response` (gate 6) went with `config_order`, `config_contributions`,
  `derive_response` and their helpers. `--nonmatching` compiles the projects' units, NONMATCHING defined in the 42
  files with a dual or equivalent function (the table's sources), as before.
- **dual.py**, **verify-cache.py**: the placed functions and the table in place of config/matched/.
- `securom.stale` went: the table is the one record of those 204 rows.
- **config/matched/** (448 files) and **config/data/** (452 files) deleted.
- verify.yml loses its `--check-response` step; docs/workflow.md's gate list, CONTRIBUTING, docs/decompiling.md, the
  match-chunk skill and tools/README.md say how a function is done now: the build is the record.
