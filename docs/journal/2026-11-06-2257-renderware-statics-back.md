# 2026-11-06: RenderWare's statics back as Android has them

**Done:** the last 20 `FAKEMATCH (#404)` comments are gone, all in `src/RenderWare`. The globals in `bacamera`, `baraster`,
`p2core`, `p2define`, `bastream`, `batkreg`, `bavector`, `babinwor`, `balight` and `baworld` are `static`, and the free list
sizes that were only `extern` are now defined with Android's values (4, 128, 64, 16, 64 and 32, each with 1 preallocated),
which the comparison checks: 129 for the raster one made `_rwRasterOpen` fail with `data at 8e2530 differs`. Their alias rows
went to `__local_<stem>_<name>`.

**Learned:** seven functions can't be plainly `static` because only drafts call them, so the matching build drops them
(see symptoms). `HeapFreeBlocksNewEntry`, `HeapSuperBlockReset`, `HeapAllocFrom` and `_NodeClone` are only called directly,
so `cl` would give them the register convention of #458: `HeapSuperBlockReset` then took `ecx`, and an explicit `__cdecl`
didn't change that.

**Decided:** those four stay external under `FAKEMATCH (#458)`, which is what that issue is about. Drafts and functions only
drafts call are `static` in the non-matching build alone, with a note.

**Next:** when the drafts calling them are accepted, the `#ifdef NONMATCHING` around their `static` can go.
