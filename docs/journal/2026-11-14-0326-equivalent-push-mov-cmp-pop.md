# 2026-11-14: --equivalent takes SecuROM's push / mov / cmp / pop for a cmp with a constant

**Done:** a tools change the contributor's user approved: `try-func.py`'s `compare_equivalent` now takes
`push r1; mov r1, imm; cmp r2, r1; pop r1` (padding allowed between) for cl's `cmp r2, imm` where SecuROM rewrote
the bytes (`fold_compares`). It's folded into one instruction before the comparison, only where cl's instruction at
that place is that `cmp` (same 32-bit register and value, no relocation), `r1` and `r2` are different 32-bit
registers other than `esp`, and every byte of it is rewritten; any address inside it past the `push` maps nowhere, so
a branch, table entry or self-reference landing there doesn't match. With it,
`CScriptResourceManager::RemoveFromResourceManager` (470510), which #2306 had brought down to these bytes, is out of
its `#ifdef NONMATCHING` and recorded as dual (`dual.py`: cl 13 equivalent, VC10 matches Steam's 475d10, certain).

**Learned:** the cracked exe's `.HOODLUM` copy of 470510 doesn't have the `mov eax, -1`: there it's one of SecuROM's
run-time sequences (`shr eax, 0; pushfd; mov eax, 0aae496e3h; push esp; xor eax, 0aa2fe503h; push 156001ch; call eax;
popfd`), so SecuROM moved the constant out of the `cmp` into a register it saves and restores round it, and our base's
maker turned the sequence back into a `mov`. `try-func.py --all` gave the same result for every function before and
after the change. Every recorded draft of a rewritten function (33) compared as equivalent in a throwaway copy
(`try-func.py --all --flags /DNONMATCHING`), before and after: only 470510 changed (DIFFERS to equivalent).

**Next:** other functions with SecuROM's run-time sequences may have the same shape with another register or
constant; this rule takes them as they turn up.
