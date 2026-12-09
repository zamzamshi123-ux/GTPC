# 2026-11-09: CStuntJumpManager::Init and its pool's copies as equivalent (#72)

**Done:** `CStuntJumpManager::Init` (49ca50) and the out-of-line `CPool<CStuntJump>` copies `GetSlot` (49c3b0), the
constructor (49c8f0) and `Empty` (49c9a0) are recorded with `--equivalent`. Init's draft differed only in `mov [esp], eax`
being `89 04 24` where cl gives `89 44 24 00`; the pool copies, which stuntjump.cpp already emits from `Pool.h`, only in
the base and index of the flag reads and a 2-byte `lea ebx, [ebx]` padding. The crack moved all four.

**Learned:** out-of-line `CPool` template copies that a compiled file already emits are worth comparing: in a moved
function their differences are often only the crack's.

**Left:** the rest of #72, as before.
