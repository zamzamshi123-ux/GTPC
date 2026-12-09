# 2026-11-13: ch22, sub_4cc5c0 matches; four more near misses read and left as drafts

**Done.** Second part of the pass of 2026-11-13-1346 (which has the ranking), from 7e0da677f.

- `sub_4cc5c0` (4cc5c0, d3d9raster.c, 1 byte) matches, with nothing bent: the Z buffer case masks the pixel format
  out of `format` in each test, as the function's camera cases do, with no `pixelFormat` local, and stores the depth
  ahead of the format in its two default arms.
- `CBulletTraces::AddTrace` (723750, 36 bytes): unchanged. The numbers that order the six dot products' terms are in
  its comment now: it's the camera matrix's up and forward rows, which don't fit the globals' first pool, and the
  number of the pool made when it overflows.
- `CTaskSimpleStealthKill::ProcessPed` (62e540, 31 bytes), `CPedAttractorManager::RestoreStuffFromMem` (5ef710, 129
  bytes) and `pluginEnvMatStreamWriteCB` (5d8cd0, 38 bytes): unchanged, with what was read and measured in their
  comments.
- `sub_45d060` (5 bytes), `IsEnvirinmentMappingSupprted` (5d8980): read, nothing compiled; five and four passes'
  notes cover what a sixth would try.

**Learned.**

- What cl knows about a value on a path, and threads jumps with, is kept for a named local, not for an expression
  it finds twice: three tests of `format & MASK` share one register and none is threaded
  (docs/symptoms/2026-11-13-1403-a-test-cl-threads-*). The form had been tried and written off as "worse (57-163
  bytes)": the threading was gone and a tail merge had appeared in its place, one statement order away.
- That lever doesn't reach a select: `GetSlot(i)`'s NULL arm is threaded to the loop's end whether the result is
  tested through a local or not (5ef710).
- A `x ? x : NULL` argument has three outcomes in cl, by form: folded away, `neg / sbb / and`, or a branch into a
  register. The original's fourth, a branch at the pushes, wasn't found (5d8cd0).
- AddTrace: a term ranks 32 times the row member's number plus 64 times the temporary's in 16 bits, so the original's
  orders come out with the temporaries as they are if the overflow pool is the 38th to 46th, where it's the 22nd;
  removing the two CVector copies into `aTraces[C]` makes it the 37th and fixes three of the five sums.

**Decided.** No tag on sub_4cc5c0: both changes read as the rest of the function reads, and each is decided by a
logged step (`retarget known`, `merge tail`).

**Next.** For AddTrace, what makes the pool the 38th: the count of the function's locals and temporaries when the
unrolled loops' `&aTraces + n` addresses fill the first pool. For 5d8cd0, which `?:` forms cl 13 leaves as a branch
in an argument (a scratch file of forms, as rgn2 did for `#615`).
