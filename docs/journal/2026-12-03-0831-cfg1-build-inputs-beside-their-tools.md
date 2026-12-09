# 2026-12-03: build inputs beside their tools (cfg1, #4886)

**Done.** Step (b) of #4886: the files of config/ that a tool reads as its input now live next to that tool.
- `config/postlink/iat.txt`, `config/postlink/delay-names.txt` and `config/pe-header.bin` → `tools/postlink/`,
  beside postlink.c. The patcher's third argument is now that folder (`tools\postlink`), and it reads `iat.txt`,
  `delay-names.txt` and `pe-header.bin` from it directly. build.py, postlink.py, matching.targets and the VS.NET
  2002/VS2005 custom build steps (gen-ide) pass it.
- `config/gta_sa.sha256` → `link/gta_sa.sha256`, beside the response file that makes the exe it describes.
- `config/playtest/` → `tools/playtest/`, playtest.py's script and ALSA settings.
- `config/deps-zip.sha256` → `tools/deps-zip.sha256`, beside package-deps.py and fetch-deps.py. The content is the
  same, so the pipelines' download key (`?v=<sha256>`) and their cache key (`hashFiles` of the file) don't change.
- `config/count-windows.csv` → `tools/count-windows.csv`. Gate 7 is now
  `tools/count-windows.py --shifts -2:2 --check tools/count-windows.csv`.

tools/README.md lists the two new top-level files (deps-zip.sha256, count-windows.csv), as check-build-tools.py wants.

**Next.** The SecuROM inputs (securom.csv, rewritten.csv, crack-nops.csv, steam.csv) into `tools/securom/`, then the
bookkeeping once #4886's design is ruled on.
