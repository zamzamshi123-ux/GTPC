# 2026-12-03: dead files out of config/ and tools/ (cfg1, #4886)

**Done.** Step (a) of #4886's plan: files that nothing needs any more are gone.
- `config/link.txt`, the asm/ tree's file list from 2026-11, with `tools/gen-asm.py` (wrote asm/ and that list once)
  and `tools/gen-units.py` (wrote config/functions.csv once, from that list and Android's tree). config/functions.csv is
  frozen data now. report.py's "still in asm/" is `build.asm_files()`, which lists the two HASP4 files.
- `config/import-thunks.csv` with `tools/thunks.py`, which only report.py read. report.py counts every function of a
  `Libraries/` unit as imported, except HASP4's, which is still asm. That's what the 222 thunk rows and the library
  slots gave between them.
- `tools/rank-drafts.py` (config/matched/ has no `nonmatching` row), `tools/issues.py` (all 384 chunk issues are
  closed), `tools/batch.py` and `tools/batch-publish.py` (PRs have been squash-merged with gh since 2026-11-09).
- `docs/data-left.md` and `docs/data-map.md`, reports of the asm data data-map.py measured. That tool went in #4875,
  and no data is left in asm/ but HASP4's at c9e000.

**Learned.** `report.py --summary` and build/report.json are unchanged byte for byte. Of the 222 rows in
import-thunks.csv, 62 are the C runtime's import thunks (unit `Libraries/C runtime`), which no library slot covers, so a
rule of "thunk unit or library slot" would have dropped them from the imported count. "Every library function but
HASP4's" keeps them.

**Decided.** `tools/reorder.py` stays. FAKEMATCH cleanups still rewrite forms, and an edit can move a function out of
the original's order. The design for config/matched/, config/data/ and the rest is on #4886, waiting for a ruling.

**Next.** Step (b): the build inputs go next to their tools (tools/postlink/, link/gta_sa.sha256, tools/playtest/,
tools/deps-zip.sha256, tools/count-windows.csv), then the SecuROM inputs into tools/securom/.
