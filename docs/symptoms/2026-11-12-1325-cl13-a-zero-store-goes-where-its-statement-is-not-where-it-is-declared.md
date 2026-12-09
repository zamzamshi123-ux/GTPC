# cl 13: a zero store goes where its statement is, declaration or not, and a find-or-append's index register follows the source

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: order

**Symptom:** the original zeroes a register (`xor ebp, ebp`) ahead of a test or call, long before the loop that uses it,
and ours zeroes it later, with other registers, an argument's register or the frame size different from there on. This is
the game-code (cl 13.00.9466, /O2) side of rw28's VC6 findings (2026-11-12-1242, 2026-11-12-1256), measured with
`try-func.py --flags /DNONMATCHING` on matching functions, which records nothing:

- `CAccidentManager::GetNearestFreeAccidentExceptThisOne` (56cf90) declares `CAccident *pNearestAccident = NULL;`, then
  `float fMinDistSquared = FLT_MAX; int i = 0;`. Splitting all three into uninitialised declarations followed by the three
  assignments in the same order still matches. Moving only `pNearestAccident = NULL;` down to just before the `while` puts
  `xor ebx, ebx` after the `FLT_MAX` store: 10 bytes, order only.
- `CWanted::ComputePursuitCopToDisplace` (562b00): with `pFurthestCop = NULL;` moved from its declaration to just before
  the `for`, the original's `xor ebp, ebp` ahead of `test eax, eax` is gone and the first argument is loaded into ecx, not
  eax, from the second instruction on (116 bytes).
- `CPlayerInfo::FindObjectToSteal` (56dbd0): with `pBestObject = NULL;` moved from its declaration to just before the scan
  loops, the frame shrinks from 0x30 to 0x2c and the zero goes from esi to ebp (551 bytes).
- `RpAnimBlendClumpGetMainPartialAssociation` (4d69a0): moving `pHighestAnim = NULL;` past one assignment, with no call
  between, still matches.

For the append, in a scratch file compiled with cl 13 at /O2 (a find-or-append over two lists, as in RpGeometryUnlock):
`list[count++] = x;` and `list[count] = x; count++;` give the same object, and `list[i] = x; count++;` (the index the
search stopped on) gives a different one, with the store indexed by the search counter (`movzx ecx, cx`) instead of the
count (`movzx ecx, si`). A `NULL` declaration moved ahead of the loop body's first call moved the `xor edi, edi` ahead of
that call. In the same scratch file neither change moved a count between a register and a stack slot, as VC6's did.
Seen in matching drafts: none in game code.

**Try:** where the original zeroes early, move the zeroing statement up to that point. With cl 13 only where the statement
sits matters: whether it is the declaration's initialiser or a separate assignment doesn't. For a find-or-append, store at
the search's index (`list[i] = x;`) if the original indexes the store with the search counter. Of the 196 game drafts not
in config/rewritten.csv or Audio, 62 have an `xor r, r` ahead of their first call. In 48 of those, ours already has every
such `xor` at the same instruction as the original. In the other 14 the gap comes from something else. Examples: an implicit
register argument (InitApplication, 7486a0), -1 kept in a register (CalcExitPts, 5924a0), a frame aligned to 8
(_rwD3D9NativeTextureGetSize, 4cd360) and a spilled counter (ClearThisBigPrint, 69ebe0, where the 24 orders of its four
zero stores give 329 to 332 bytes against 330). No game draft has a find-or-append.
