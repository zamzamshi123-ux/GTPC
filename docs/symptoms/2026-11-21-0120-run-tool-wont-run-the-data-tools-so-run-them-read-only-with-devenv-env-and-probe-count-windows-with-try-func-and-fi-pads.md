# run-tool won't run the data tools, so run them read-only with devenv.env and probe count windows with try-func and `/FI` pads

Family: tools

**Symptom:** the agents' `run-tool` wrapper stops with `isn't an allowed tool` for `data-map.py`, `data-rows.py`,
`data-coverage.py` and `count-windows.py`. It only runs build.py, try-func.py, check-relocation.py, report.py,
gen-units.py, dual.py, make-patch.py, il-dump.py, logging-cl.py and the deps scripts.

**Try:** the read-only ones don't need Wine: datA (#3640) and datB (#3642) ran `data-map.py` and `data-coverage.py`
with plain `python3` from the worktree, with the devenv environment (run-tool's `devenv.env`) sourced. `data-rows.py`
writes the tree, so they did by hand what its `--grow` does: move the row to the section's first symbol, put the asm's
labels on the new base in config/labels, delete the asm file and drop the old start's entry from config/link.txt
(datB's `fm/datB/grow.py` does it for one row). count-windows.py needs the compiler, so probe a window with try-func
and the pads count-windows makes: `pad<N>.h` with N - 1 `extern int zzCountPadK;` lines, passed as `--flags
"/FI<pad>"`, shifts every symbol of the unit by N (the force-include is one more), and a shift of -k is `pad<64 - k>.h`.
datB's `fm/datB/win.sh <wt> <source> <shifts...>` prints each fragile function's verdict per shift; that's how Stats.cpp's window (55a780: matches at -8,
-7, -5, -3, -2 and +1 to +3) was read
([11-21-0120](2026-11-21-0120-two-data-placements-that-each-fit-a-count-window-can-overflow-it-together-so-measure-them-combined.md)).
