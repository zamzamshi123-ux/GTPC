# SecuROM's push / mov / cmp / pop for a cmp with a constant

Folded into docs/decompiling.md#where-the-rewritten-forms-come-from on 2026-11-14.

Family: tools

**Symptom:** a function `config/rewritten.csv` lists differs only where cl has `cmp r2, imm` and the original has
`push r1; mov r1, imm; cmp r2, r1`, padding such as `lea ecx, [ecx]`, and `pop r1`, so it's longer by those bytes
and every branch after it is shifted. Seen in `CScriptResourceManager::RemoveFromResourceManager` (`470510`, moved):
`push eax; mov eax, -1; cmp esi, eax; lea ecx, [ecx]; pop eax` for cl's `cmp esi, -1`. In the cracked exe the `mov`
is one of SecuROM's run-time sequences (`shr eax, 0; pushfd; ... call eax; popfd` at 156b2df), which our base has put
back as a `mov`.

**Try:** nothing in the source; since 2026-11-14 `try-func.py --equivalent` takes the four for cl's `cmp` where all of it is
in rewritten bytes (two different 32-bit registers, not `esp`, the same register and value as cl's, nothing jumping
into it), and `dual.py` then says whether it's dual: 470510 is. docs/decompiling.md, "Where the rewritten forms come
from", has the rule.
