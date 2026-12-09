# gc6: the reduced material list (#96)

**Done:** `UseReducedMaterialListCB` (4c8b60) matches, with the two out-of-line helpers it inlines, `sub_4C8B00` (4c8b00,
the material comparison) and `AddUniqueMaterialToList` (4c8b30, Android's name). The comparison's body was an empty
`if`, which cl drops with its condition before inlining; with `return false;` in the `if` and after it, as the out-of-line
copy at 4c8b00 shows (tests made, false either way), the comparison came out byte for byte and the inlined search loop
stayed, empty, as the original has it. The append returns 0 (4c8b30's `xor eax, eax`), where Android's is void. The
callback then only differed in its returns: an early return for the unique-materials test, where Android has an `if`
round the loop, gives the original's one epilogue. The callback is static again, as in Android.

**Learned:** docs/symptoms/2026-11-11-1920-an-if-whose-body-is-the-same-return-keeps-its-tests-an-empty-body-doesnt.md.

**Tried, left:** `CreateInstance` (4c9680, the same two swapped stack slots after else-NULL, a ternary, the negated test,
an outer declaration before and after pClump, separate declarations, and Android's if/else in both orders, which gets
the slots but not the merged fallback block). `PreprocessHierarchy` (4c8e60) only looked at: registers from the first
position on. `HandlePadButtonUp` (744930, win/event.cpp, not claimed, only compiled with edits that were put back): two
tests of the debug-pad flag, a ternary on it, PadID = 0 first, the negated test, `== true` and an inline getter all
leave the `xor edi, edi` else in line. `GetTexturePoolsMemoryUsed` (730660): a for loop from the count down to 1 or
from count - 1 down to 0, `while (i--)`, the sum reversed and the decrement in the test; the `i - 1 >= 0` form gets
total into edi as the original has it, but with the count in eax and a `lea ebx, [eax + 1]`.
