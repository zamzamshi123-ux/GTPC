# 2026-11-12: base/index swap sweep over the drafts

**Done:** scanned every `nonmatching` draft (game and RenderWare, not equivalent/dual, moved functions skipped, swaps in
patched ranges set apart) for instructions that differ from the original only by base/index order, aligning our and
the original's capstone listings on a canonical form (`/home/owner/.cache/gtasa-pc/helpers/bixscan.py`; it reads the
`build.py --nonmatching` objects, or with `-s` the object `try-func --flags /DNONMATCHING` leaves). 18 drafts have such
swaps outside rewritten bytes; 6 were held by other passes (6098f0, 66ebe0, 59d7f0 and 80b5d0 by the 1-5-byte pass,
5f1fa0 and 614720 by the slot pass), the other 12 were tried here. None matched. `CShadows::CastShadowEntityXY`
(7086b0) went from 2084 bytes to 488 with the plane read through a reference.

**Learned:** under VC6 (RenderWare) these swaps don't move with the source form of the sum (symptom file of the same
time). In cl 13 code they sit inside larger register or frame differences in every draft found here except 7086b0;
counter changes (each loop shared or block-scoped, one at a time and all) did nothing for 7086b0's two.

**Next:** 7086b0's remaining differences (slot order, third edge's interpolation, transform x line) are listed in its
comment; the far drafts (40c6b0, 45f380, 4caea0, 805f40, 81e720) need structural work before a swap is worth chasing.
