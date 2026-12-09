# 2026-11-13: blk2, block-layout drafts read with the block-layout log

**Done:** ran #2110's `blocks` log on the drafts whose remaining difference is block layout, compared our compile with
variants, and looked for the decision that differs.

- `CEventDamage::ComputeDamageAnim` (4b3fc0) **matches**: `merge tail n=1 lines 1799-1799 ... kept jmp@1817` showed the
  skip branch's `ANIM_STD_NUM` store kept because the optimiser's threading of bSkipAnim made that path's jump the
  newest in the end label's list. Storing after the flag's test (`if (bSkipAnim) m_nAnimId = ANIM_STD_NUM; else {...}`)
  flips the pair (`lines 1815-1815 ... kept jmp@1802`).
- `CAEPoliceScannerAudioEntity::Service` (4e7630) **matches** (al1 had it as block layout): the log kept the
  waiting-to-play case's FinishedPlayingScannerDialogue copy; a 48-form sweep of the three cases (else-if, `{ F();
  break; }`, `{ F(); return; }`, `||`) found that both stop tests as `{ F(); break; }` with the loading case's tests
  joined by `||` keep the last case's copy, as the original does.
- `IsEnvirinmentMappingSupprted` (5d8980): 84 + 20 forms; tail merges keep only the first copy (tail in an `else`) or the
  last (top-level final return), `sunk` the one before the epilogue; the original keeps the second. Still 23 bytes.
- `CTaskSimpleStealthKill::ProcessPed` (62e540): the push's place follows the return block's place at `order regs`;
  the original needs a later move of that block, which no form gave. Still 31 bytes.
- `CPedGroupIntelligence::Process` (5fc4a0): no `retarget known` line at all; nothing in a cut-down copy makes the
  optimiser thread the unrolled loop's last pass. Still 2 bytes.
- Not taken: `_rwD3D9Im2DRenderOpen` (7fb480), claimed by Almamu's rw1 within the last 6 hours, and VC6's log has no
  block layout anyway. branch-only.txt's other B/D entries are matched (583b40, 63a690, 650bb0, 4e1180); its mixed
  entries 4e7990 (`mov ax` vs `mov eax`) and 45d060 (load order) aren't layout.

**Learned:** symptoms 2026-11-13-0404-* (which copy a cross-jump keeps from the jump list's order: a threaded flag's
store, a `break` inside the arm, first-or-last only; and a late register save following the return block at
`order regs`), and 0405 (a copied `build/` can hold a stale logging C2.DLL: remove `build/logging-cl/BIN`).

**Helpers:** `build/x/` in the blk2 worktree, and `/home/owner/.cache/gtasa-pc/helpers/blk2/`: `sc.py` (asm listing
against a `/FAsc` listing, jump targets as instruction indexes, `NORM=1` ignores memory operands), `fv.py` (whole-function
variants of a unit through the logging compiler), `gen.py`/`one.py` (5d8980 shape sweeps), `psv.py` (4e7630's case
forms), `evv.py` (Events.cpp replacements).
