# 2026-11-16: CVehicleModelInfo::PreprocessHierarchy (4c8e60) read masked (dec2)

**Asked:** the least-attempted drafts, in the order 759790, 5f1fa0, 6e1a60, 4c8e60, 4c4570, 5dad00. Only 4c8e60 was free:
759790 (zsrv, 21:06), 6e1a60 (zsrv, 21:43), 4c4570 and 5dad00 (SalihOPP, 21:43) have live claims, and 5f1fa0 has an open
PR (#2935).

**Done:** 4c8e60 read with every register one token, every `[esp+n]` one slot and every relocated field one address.
16 of 404 lines differ, and no statement does: the first loop is the original's but for its slots, and the four hunks
are all the second loop's zero (`xor ebp, ebp; cmp eax, ebp` at the assoc test and the pParentCloneAtomic test, then
pParentWheelAtomic in ebp on the wheel path). The logging compiler has the function's zero (tv0, 35 refs) dropped in
the first colour pass at prio -2, with ebp going to a temporary at prio 154. libGTASA's rows back the clone arm ahead
of the collapse arm (ch25's form) and have nothing from line 1517 to 1540. That's a gap Android doesn't compile, but
PC's code has nothing more there either. Noted in the draft's comment. No code changed.

**Learned:** a masked read has to mask the relocated fields too. An object's relocations hold 0 or an addend
(`push 0`, `add eax, 14h`) where the exe has the address, and they counted as differences (86 lines against 16).

**Next:** 4c8e60 comes down to the zero's priority in the second loop. Nothing in Android's text or libGTASA's rows and
DWARF supplies a statement for it.
