# 2026-11-15: private compile folders, and a cache key that covers /FI (tl2)

**Done:** the fix for docs/symptoms/2026-11-15-0251-* (#2569).
- Only `build.py`'s own link compiles into `build/src`, `build/src-nonmatching` and `build/src-od` (`build.SHARED`, set
  by its `main`). Any other caller of `build.compile_source` (try-func, make-patch, report, rank-drafts, dual's cl 13
  side) compiles into `build/tmp/<pid>-<random>/`, made once per process and removed when it ends (`private_folder`).
  The /Od copy and `--frame`'s listing go there too. What `--accept` records comes from that run's own objects.
  `try-func.py --keep DIR` copies them out for reading. A folder left by a killed run is removed by the next one after a day.
- `il-dump.py` works in a folder of its own run as well, not in `build/il-cl/work`. Its toolchain copy goes in under
  a name of its own, so two first runs can't remove each other's.
- The cache key (`build.compile_key`) now covers the files that extra flags name: a `/FI` file's contents and the headers
  it reaches, and headers reached through an extra `/I` folder. The header walk (`build.include_tree`) also looks next to
  each file further up the include chain, as cl does for quoted includes. Without such flags every key is the same as before:
  all 461 sources' digests were compared with origin/main's code. Relative and Unix-absolute `/FI` and `/I` paths are
  passed to cl as absolute ones (`resolve_flags`). cl runs in the private folder, and under wine `/FI/tmp/x.h` fails
  with D2004 (`/FI` requires an argument).
- Every cache write (compiled, assembled, VC10) goes through `build.store_in_cache`: a `mkstemp` name in the same folder,
  then `os.replace`. On Windows a replace that fails because another process is reading the entry keeps that entry.
- `tools/verify-cache.py` compiles again, past the cache, every key this tree reads (each matched source, with and without
  NONMATCHING, each at /O2 and /Od). It compares what it gets with the entry: sections, relocations by name, symbols. The
  timestamp, `.debug$S` (it holds the object's path) and `.comment` (RenderWare's headers put `__DATE__ __TIME__` there)
  are left out. `--includes` checks the header walk against `cl /E`.

**Learned:**
- On `~/.cache/gtasa-obj-cache` (185,931 compiled entries), the keys of 8f0eafa3d had 579 entries: **0 bad**. None sits
  under a key that build.py or try-func --all reads for current main. The poisoned entries solo100 found are under
  `/FI` sweep keys of older trees. Nothing can recompute those keys, and none of them can be hit now: a `/FI` key now also
  covers the file's contents. Nothing has to be removed. The whole `compiled/` folder can be deleted to free space (one
  cold build, about 2 minutes, makes the current entries again).
- `cl /E` over all 458 C/C++ sources: the walk reaches every file of src/ the preprocessor reads. Only the SDK headers
  (deps/) are left out, as before.
- Two compiles of one file differ in the COFF timestamp, in `.debug$S` (it has the `/Fo` path, so private folders show up
  there too) and, for RenderWare files, in `.comment`. The link discards all three.

**Shown:** four `try-func.py src/Game/Core/Camera.cpp --flags /FI<n decls>` sweeps over n = 0-15 ran at once in one
worktree, in four different orders, with one fresh shared cache. Their outputs (270 verdicts per shift) were identical,
and identical to a serial sweep with its own fresh cache. 518500 differs at n = 9 and 51a740 at n = 11-15. Rewriting one
`/FI` path with 8, then 9, then 8 declarations gave matches, DIFFERS, matches. A full build with an empty cache matched in
140 s, and again from that cache with `build/` deleted in 32 s (3,690 objects from the cache, nothing assembled).

**Decided:** keys without file-naming flags stay byte-for-byte what they were, so the warm caches in every worktree and on
the runners keep working. A version bump would have invalidated the poisoned `/FI` entries as well, but those are
unreachable already.
