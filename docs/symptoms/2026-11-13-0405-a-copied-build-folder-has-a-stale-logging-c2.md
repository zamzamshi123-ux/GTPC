# A worktree's copied build folder can hold a logging C2.DLL without the newest hooks

Folded into docs/decompiling.md#the-logging-compiler on 2026-11-14.

Family: tools

**Symptom:** `logging-cl.py` runs and logs the inliner, constants and registers, but no `blocks` lines (or no `x87`/
`sched` lines), although the worktree's `tools/patch-c2.py` has them. The copy in `build/logging-cl/BIN` was made by an
older patcher, and its `C2.DLL` is newer on disk than `tools/patch-c2.py` (the `build/` folder was copied into the new
worktree after checkout), so `logging-cl.py`'s age test doesn't remake it.

**Try:** `rm -rf build/logging-cl/BIN` (or `VC6`) in the worktree and run `logging-cl.py` again: it prints the
patcher's summary line (`... block layout hooks 8d6 bytes at 108ad000`) as it remakes the copy. Seen in blk2's worktree
on 2026-11-13.
