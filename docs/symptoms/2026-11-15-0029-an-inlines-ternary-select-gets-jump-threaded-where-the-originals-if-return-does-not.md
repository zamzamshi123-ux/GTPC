# A header inline's ternary select is jump-threaded where the original's if/return isn't, and moving a template member after its class costs two symbols

Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.

Family: calls

**Symptom:** a loop over a pool (`p = Pool.GetSlot(i); if (p) switch (p->GetType()) ...`) where the original works
GetSlot's NULL out into a register (`jns` / `xor ecx, ecx` / `jmp`) and then tests the pointer (`cmp ecx, esi`), but
cl jumps from the flag test straight to the loop's end and tests the pointer with add's flags. Rewriting the caller
(a `continue`, `== NULL`, the pointer in or out of the loop, other loop forms: ~65 variants) never changes it.

**What it is:** our `CPool::GetSlot` was a one-line ternary, `return (m_aFlags[index] & 0x80) ? NULL : (T *)&...;`.
libGTASA's rows show an if/return: a row at Pool.h:349 column 5 (the test) and the return two lines lower at 352, no
inlined call inside it (r15c gives 349:5 + 352 for `if (...) return NULL; [else] return ...;`, and one line with three
columns for the ternary). With the if/return, cl 13 keeps the select and
`CPedAttractorManager::RestoreStuffFromMem` (5ef710) matches as written. Every other GetSlot caller compiles the same;
the one other flip was `CRadar::DrawRadarSection` (586110, two x87 loads in the other order: one more front-end node
from `CTxdStore::GetTxd`'s inlined GetSlot), which goes back with Android's own `TransformRealWorldToTexCoordSpace`
(`texCoord /= 500.0f;`, unbracketed difference) - a FAKEMATCH (#2503) site gone.

The original also defines GetSlot AFTER the class (DWARF decl_line 347, with New, Delete, GetAt, GetIndex and eleven
more). Doing that adds exactly two symbols to every unit from Pool.h on (il-dump on PedGroup.cpp and Stats.cpp: every
symbol after Pool.h moves +2; in-class if/return moves none), and that flips the pad-less count-fragile 55a780
(ConstructStatLine), 5bd830 (LoadHandlingData) and 5f8180 (PedGroup's chat allocator). Pads of 0-34 more declarations
after Pool.h never bring all three back (5f8180 matches at one count mod 64).

**Try:** when a caller-side rewrite can't stop a branch being threaded through an inline's result, look at the inline's
shape in libGTASA (helpers/hdraudit/show.py NAME): a ternary where the original has an if/return is enough. Change the
statement shape in the class first; a move after the class costs two symbols per template member.
