# Equal-priority stores issue in source order, and a struct copy's last store ties with them

Folded into docs/decompiling.md#the-scheduler on 2026-11-14.

Family: order

**Symptom:** in a block that fills locals (a DirectSound buffer description, a vertex), the stores of constants are in
the original's order but one store of a copied value (a dword of a struct copy) sits elsewhere among them; moving the
whole copy to that place changes the registers the copy uses.

**Try:** read the `sched node` lines: stores of immediates to address-taken locals all get the same priority, and so does
the one store of the copy whose register isn't reused afterwards (the others have higher priority from the register's
next use), so they issue in block order, and the tie-break is the statement's place. Registers, though, are chosen
before scheduling from the same order, so try the copy at each place together with the order of the statements that
use registers near it (an address taken, a constant shared by two stores) and keep a form that gets both. sub_4d8490
(4d8490) matched with the GUID copied right after `dwSize` (56 of 264 orders of the three register statements match;
the copy anywhere else, or `nChannels` after `wFormatTag`, doesn't).
