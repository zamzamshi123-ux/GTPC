# VC6: a found test after the if/else and a compound `|=` give a search loop's registers

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** a search over a bitmap (`_rwFreeListAllocReal`, 801c30) where everything is the original's but the
registers: VC6 keeps the free list in ebx and the link in ebp with a two-local frame (`sub esp, 8`), where the original
has the free list in ebp, the link in edi, the byte index in esi and j in ecx (`sar edx, cl` with no copy), one local
(`push ecx`) and checkEntries in the free list's dead argument slot; and the full byte's `checkEntries -= 8` sits after
the found arm where the original moves it to the end of the function. Heap at function scope, the full byte's test first
or with a `continue`, and declaration orders had been tried.

**Try:** two plain changes, found by a sweep of single-statement forms scored with `tools/rank-drafts.py`. Mark the bit
with `heap[i] |= mask;` instead of `heap[i] = heapElement | mask;` (60 differing lines to 3: VC6 still ors into the byte
it read, `or bl, dl`, and the registers become the original's), and test `if (freeEntry) break;` after the
`if (heapElement != 0xff) {...} else { checkEntries -= 8; }` rather than inside its first arm (3 to 0: the original's
`test eax, eax` after the address sum and the full byte's block at the end). Android's version, a later revision, has
the first form and returns from inside the loop.
