# A masked local is coloured or stored; only a compiler temp takes a round-robin turn

Folded into docs/decompiling.md#scratch-registers on 2026-11-15.

Family: locals

**Symptom:** the original computes a flag as a dword in the NEXT scratch register (`mov ecx, [m]; and ecx, 1; test cl,
cl`) and every scratch register after it is one round-robin turn ahead of yours (`mov al, [m]; test al, 1`, 745920
`Resolutions`, 4d47f0's lead). Keeping the dword `and` (#2636: block the demanded-bits narrowing with a second use that
cl folds late) is not enough: where the value lives decides whether the pick turns the pointer.

**Try:** know the three outcomes before trying forms. An int local read through `(RwUInt8)` and kept alive by a
late-folded reader (`bool bDebug = false; if (bDebug) printf("%d", excl);`, `excl && excl`, `bDebug ? 0 : excl`)
gives the dword `and` and `test al, al` but COLOURED (colour log `pick ... -> eax`), so no turn. With a bool conversion
of it (`bool b = excl;`, `(bool)excl`) the local gets a stack home: the `and` is then a scratch temp picked round-robin
(ecx in 745920, and every later register becomes the original's), stored to the home (`mov [esp+8], ecx`). A byte local
gets a slot and a stored `and cl, 1`. Only a compiler temp local to its block gets the turn with nothing stored, so the
narrowing has to be blocked inside one block, and an identical expression in a reader block is not shared with the
test (no CSE across blocks), so it doesn't do it. Kit: ida/scratch13 rothook.py plus the try-func runs in 745920's
comment.
