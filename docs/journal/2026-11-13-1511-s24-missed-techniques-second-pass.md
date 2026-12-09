# 2026-11-13: s24, the missed-techniques second pass (S2-S5, S11): three matches, one draft 23 -> 4 bytes

**Done.** Took the drafts the brief's SECOND PASS lists for S2-S5 and S11 that nobody had claimed in the last six
hours (627600, 6f86a0, 7c8060, 8149e0 and 759790 were Almamu's fleet's), measuring with a sequence diff of the two
instruction streams (`build/s24/sd.py`, registers kept, targets and absolute addresses normalised).

- `CTaskComplexFollowNodeRoute::CalcGoToTaskType` (66ebe0) matches with ch21's reference local for the index clamp's
  two GetSize() reads (S3). Android has no such local: FAKEMATCH #2264.
- `CTaskComplexWalkAlongsidePed::ControlSubTask` (685170) matches with both clumps read as `m_pRwObject` (S2). One site
  alone is 260/263 bytes, 1-8 valued-local probes with the getters change nothing, so it's the getter's scratch-register
  turn, not a count. Untagged: Android writes `RpAnimBlendClumpGetAssociation(...->m_pRwObject...)` at 192 sites
  against 7 with the getter.
- `TextureDefaultRead` (7f40f0, VC6) matches with batextur.c's helpers in the binary's address order
  (docs/symptoms/*-vc6-a-callee-defined-above-*). Not in the S11 list's sense (the "last-line" read-twice form doesn't
  apply); found by asking why the image only ever lives in memory.
- `IsEnvirinmentMappingSupprted` (5d8980) 23 -> 4 bytes (S5): a flag set by the blend test (FALSE unless it passes,
  then the texture-count flag) and tested once lets cl thread the blend failure into the count test's `return FALSE`,
  laid out in place; with the last two tests as separate ifs and the final return in an `else`, the first copy is kept.
  32 if/else/nesting layouts without the flag all stay at 23. Left: `movzx eax, al` before `and eax, 1`.
- #2193: of the 128 getter/member subsets of PlayerControlFighter's seven reads, two match (all members, and all but the
  break-fight `->GetPosition()` read), so the bytes don't settle it. #1162: Android's Vehicle.cpp never writes `m_pMat->`,
  so S2's "Android's own spelling" argument doesn't help there; not touched.

Unchanged, notes added: 6d05e0 (the gap is fMult's three 1.0f loads; no MIN/MAX reaches it), 4e2ee0 (MIN/MAX macro and
CMaths mixes for the bike clamp, 12-34 instructions), 5d13e0 (the ms_bFailed exit copy follows the tag failure's copy
in the `regs` order, so S5's rule always deletes it), 46b460 (1900's failure spelling compiles identically), 557530 and
7086b0 (their Min/Max code already matches; the gaps are elsewhere).

**Learned.** VC6's allocation of a caller depends on whether a same-file callee is defined above it, so the original's
function order is evidence for the source's. S4's macro lever didn't apply to any of the five Min/Max drafts tried: in
each, the Min/Max code already matched and the gap was elsewhere.

**Next.** Check other register-only RW drafts for callees our files define above them that the binary puts below.
