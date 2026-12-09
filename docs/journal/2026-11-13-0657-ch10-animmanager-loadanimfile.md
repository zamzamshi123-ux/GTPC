# 2026-11-13: CAnimManager::LoadAnimFile's draft, 2444 bytes off to 1003 (ch10)

**Done:** a structural read of `CAnimManager::LoadAnimFile(RwStream *, bool, const char (*)[32])` (4d47f0, 3552 bytes,
#104) against its draft, which was Android's code and 0x98 bytes longer than the original. It's still a draft: 0xdd4
bytes against 0xde0, 1003 bytes differing where 2444 did, and every difference left is a register or a stack slot.

- The two formats are an `if` and `else` with the `ms_numAnimations` update shared after them. cl lays the old format
  out first by itself; the `new`s' EH states say the ANP2/ANP3 path is first in the source.
- `if (!pAnimBlock) { ... } else if (pAnimBlock->m_numAnims == 0)` in both paths (the new block's arm is first in the
  asm), and one `pAnimBlock` declared for both (1492 bytes from 2023 at that point).
- The old format's KRT0 keys have no clamps in this binary: Android's six `if (CMaths::Abs(...) > ...)` are newer.
- The ANP2/ANP3 path had drifted from Android's: `pPreAlloc = NULL` is its initialiser again and the keys are read
  through `&pAnimSeq->GetKeyFrame(0)` / `GetCompressedKeyFrame(0)` (the asm has their dead flag test). PC stores the
  sequence count before the block index and the run-compressed flag.

**Learned:** the EH states' order as evidence of source order (symptom 2026-11-13-0657). The function is unusually
sensitive: the allocator log gives the hierarchy pointer's induction a weight of 2 and the ANP2/ANP3 path's `pAnim`
pieces 4, 8 and 12, and the original has all of them in memory, so a block or a reference more or fewer somewhere in
each loop is what's missing. Naming the list loop's key moved `pAnimBlock`'s reload to the original's without touching
that code.

**Decided:** left as a draft with what was tried in its comment. It stays outside `#ifdef NONMATCHING`, as before, for
the inline copies it makes cl emit, and the build still matches with the new body.

**Next:** whoever takes it: find what makes `pAnim` (ANP2/ANP3 path) and the old path's induction memory variables.
The original reloads `pAnim` for `SetAnimSequences` and `IsUncompressed` through scratch registers, as if each inline's
`this` were a separate value.
