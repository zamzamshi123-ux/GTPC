# 2026-11-12: SkinGeometryWrite under VC6 (rw20)

**Done**
- rpskin.c's `SkinGeometryWrite` (7c6c30) matches with `if (!success) return NULL;` in each branch of its
  native/non-native `if`, out of `#ifdef NONMATCHING` (FAKEMATCH #1902). Android tests `success` once after the
  `if`/`else`, which VC6 compiles to one test the branches share. The original has a test and an epilogue in each, as
  in docs/symptoms/2026-11-12-0024-vc6-epilogues-follow-where-the-source-returns.md.

**Learned**
- Taking a `static` out of `#ifdef NONMATCHING` when a matched function refers to it breaks the link until it's
  accepted, and `try-func.py --accept` refuses after a failed link. Build to `matches` first, then make the edit and
  accept straight away, before building again.

**Next**
- SkinGeometrySize and RpSkinCreate are zsrv's (rwp2c); SkinGeometryRead and SkinAtomicRead are still drafts.
