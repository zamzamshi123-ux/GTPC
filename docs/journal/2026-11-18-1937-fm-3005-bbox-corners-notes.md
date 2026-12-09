# 2026-11-18: ComputeEntityBoundingBoxCornersUncached's FAKEMATCH, notes only (#3005)

**Done:** 15 variants of `CPedGeometryAnalyser::ComputeEntityBoundingBoxCornersUncached` (5f1fa0) with
`try-func.py --diff`, for the two parts #3005 tags. No natural form matched for MainVecPerp, so the tags stay. Their
comments now list what was tried.

**Learned:**
- FLT_MAX bounds, ahead of `ped_base`:

  | form | result |
  | --- | --- |
  | `bbmin.z = FLT_MAX; bbmin.y = ...; bbmin.x = ...;` (and bbmax the same) | matches |
  | `bbmin.x = ...; .y; .z;` | 19 bytes (the first store goes to x, at `[esp+0x34]` where the original has z at `[esp+0x3c]`) |
  | `bbmin.Set(FLT_MAX, FLT_MAX, FLT_MAX);` | 19 bytes, the same as x, y, z |
  | `bbmin = CVector(FLT_MAX, ...);` (Android) | 0x30 bytes longer, a different frame (2491 bytes in #3005) |

  cl stores the immediates in source order, and the chain `x = y = z = K` evaluates right to left, so it gives the same
  bytes as separate z, y, x stores. Neither form has evidence behind it. z, y, x written out isn't more natural than the
  chain (the same function's `corners[0].z = corners[1].z = ... = fHeight` is a chain in Android), so the chain stays.
- MainVecPerp: the original computes only `-MainVec.x` into `MainVecPerp.y` (`fld [esp+0x3c]; fchs; fstp [esp+0x5c]`,
  after the third arm's `pop edi`) ahead of the first ABS block. Every form after the sums is 224 to 228 bytes off:
  Android's CVector copy, `Set`, member stores in x, y, z or y, x, z order, `CVector MainVecPerp(...)` declared there,
  `OffsetLength`/`OffsetWidth` declared at their use, and the sums written as `= ABS(a); += ABS(b);`. In each arm after
  `OffsetWidth2` it's 781 bytes off, with the frame changed. After each arm's `Normalise()` it's 2272. `CMaths::Abs` or
  `fabsf` for ABS gives `fabs`, and the function is 0x49 bytes shorter.

**Decided:** notes only. Both tags keep their code. Neither forms nor rows back anything beyond the issue's evidence.

**Next:** #3005 stays open. Closing it would need evidence for libGTASA's row-less lines 384-388 and 514-520, or another
lever that puts one statement's partial computation ahead of the ABS blocks.
