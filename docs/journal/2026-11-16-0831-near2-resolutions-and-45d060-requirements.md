# 2026-11-16: Resolutions (745920) and sub_45d060 (45d060): exact requirements, no match (near2)

**Done:** the two PC-only drafts from worklist 15, notes only, no code changed.

- 745920 `Resolutions`: asm14's in-place def with a dead reader in the arm is 2 masked, the home store
  `mov [esp+8], ecx` where the original has `test cl, cl`. A logging C2 with narrow_bits_pass patched out still fuses
  `(RwUInt8)(x & 1)` into `test al, 1`, so the fusion is earlier (symptom 2026-11-16-0831). New forms tried, none
  exact: the in-place def tested as `(RwUInt8)`, `(bool)`, `& 0xff` or `& mask` (a const local), a byte local, the
  variable reused for SendMessageA's index, and an inline with a dead early return tested as `(RwUInt8)`. They give
  the coloured eax (102 bytes) or the stored ecx (221). The colour log has the local as the first node (prio 64, every
  score 0), so class order gives it eax.
- 45d060: the region simulator (helpers/f58/sim.py) with heights and succs recomputed for each region end confirms
  ch26's requirement exactly: the second region has to end at its node 5 to 9 (after tx's store, no later than pos.z's
  store). A node count can't put a cut there: it'd take 72 more nodes ahead of pos.z, and a copy line takes none
  (`* 1.0f`, `(float)(double)`, `+ 0.0f` leave the node count and the code unchanged). `try`/`catch (...)` round
  either copy doesn't end the block. A `goto` sharing one at/up/right copy between the cases is 161 bytes.

**Learned:** the `(u8)(x & 1)` fusion isn't the demanded-bits pass. A copy-only float statement takes no `#615` even
with a `* 1.0f` or a double round trip.

**Next:** 745920 needs the `and` as a scratch temporary that a byte test reads, with no home. 45d060 needs a block
end between tx's load and at.x's that leaves no code. Both are recorded in their comments.
