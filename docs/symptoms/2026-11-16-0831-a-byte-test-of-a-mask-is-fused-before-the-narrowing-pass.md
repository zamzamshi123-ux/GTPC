# A byte test of a mask is fused into `test al, 1` before C2's narrowing pass

Family: locals

**Symptom:** the original masks a dword and tests its low byte, `mov ecx, [flags]; and ecx, 1; test cl, cl`, where cl
gives `mov al, byte ptr [flags]; test al, 1` for the mask in the test, `(RwUInt8)(x & 1)`, a one-use local or an
inline returning it (745920 `Resolutions`). It's easy to blame the demanded-bits pass (narrow_bits_pass 1072C8AB,
2026-11-15-1257), but it isn't that: with its call patched out of the logging C2 (107356db to `83c4049090`) the same
sources still give `test al, 1`, on a dword load (`mov eax, [flags]; test al, 1`). The fusion happens once the masked
value is in the test's own tree, before CSE (a second live `vm.flags & 1` in the same block shares only the load, and
the test is still `test al, 1`).

**Try:** keep the `and` a separate def of the test. A local that isn't forwarded early (read twice, or behind a dead
early return in an inline) gives `and eax, 1; test al, al`, but it's a colour node, coloured first with every score 0,
so it takes eax and its load is coalesced into it (no round-robin turn). A local whose int read is forwarded late (an
in-place `n = flags; n &= 1;` with a dead reader in the arm) gets the original's scratch ecx and turn, but keeps a home
store, as dead-store elimination ran first, and the int test merges into the `and`'s flags. No form found has both.
Scratch files: build/n2/lc/ in the near2 worktree (mk.py, lc.sh; patch.py there patches the logging C2 and restores it).
