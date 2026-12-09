# 2026-12-03: the SecuROM inputs in tools/securom/ (cfg1, #4886)

**Done.** Step (c) of #4886: `config/securom.csv`, `config/rewritten.csv`, `config/crack-nops.csv` and
`config/steam.csv` → `tools/securom/`, beside securom.py, the Compact build's one Python step, which reads the first
three. steam.csv is dual.py's. Paths are updated in securom.py, securom_bytes.py, try-func.py, dual.py,
find-rewritten.py, build.py, postlink.py, report.py, check-relocation.py, gen-ide.py (matching.targets'
`GtasaPostlinkData` is now `tools\securom\*.csv`, so rewritten.csv, which `securom.py --apply` reads too, is an input
of the step), the docs, the match-chunk skill and seven comments in src/ (same lines, comments only).

**Next.** The pass still reads `config/functions.csv` for its 204 slot sizes. #4886's design folds those, and
rewritten.csv's kind and ranges for the same rows, into securom.csv, so the build reads one file.
