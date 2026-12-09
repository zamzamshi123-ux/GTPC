# A constant copied twice into a flag gives the flag, and the constant, ebx

Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.

Family: locals

**Symptom:** a byte flag that lives across calls sits in `bl` in the original, with `ebx` pushed at the function's entry, and
another byte local is spilled; ours gives `bl` to the other local, saves `ebx` only round its use (`push ebx` in the middle
of the function) and spills the flag. Somewhere else in the function, in code the flag never reaches, the original also
stores one constant twice from `bl` (`mov bl, 1; mov [esi+32h], bl; ...; mov [esi+60h], bl`) where ours uses `al`. The
logging compiler has the flag at a low priority (`_found_pack$ prio=2 weight=-2`, `memory`) and the constant with only that
other place's references (`constant bucket=1 ... refs=2 key=1`, `-> eax`).

**Try:** look for a second assignment of the same constant to the flag, on a path the first one dominates, even where it
changes nothing. C2 counts a constant's references after its global optimisations, and a use only joins the constant's
temporary when an earlier use dominates it: one `found_pack = true` is an immediate, two are two references of the
temporary, which then lives across the calls between them, can only have `ebx`, and has it everywhere in the function, so
the unrelated stores use `bl` and `ebx` is saved at entry. The flag is a copy of the temporary, takes the same register,
and the copies leave no instruction. `CMenuManager::ProcessFileActions` (578d60) matched with `found_pack = true;` repeated
in the `if (fid > 0)` arm, before or after `CloseFile` alike (FAKEMATCH #2113, as Android's has no such line): `refs=4`,
`_found_pack$ prio=17 weight=10 -> ebx`, the temporary `-> ebx`, SaveSucessFull on the stack. What doesn't do it, each
removed before the constants are counted or leaving a `cmp`: `== true`, `>= 1` and `< 1` spellings of the tests (the
constant gets `ebx`, but the `cmp bl` stays), a non-zero initial value for the other local, dead stores to an unused
local, the flag declared at function scope (the constant is then loaded once at the top and used by every case).
