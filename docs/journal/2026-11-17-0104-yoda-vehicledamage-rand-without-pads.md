# 2026-11-17: VehicleDamage's rand test without nRand and the four pads

**Done:** `CAutomobile::VehicleDamage` (6a7650) still matches with the front bumper's 1-in-4 test written
`0 == (CGeneral::GetRandomNumber() & 3)`, in place of `(uint8)(nRand = CGeneral::GetRandomNumber() & 3) == 0` and the four
`int nPadN = 0; nPadN++;` locals that put back the count of valued locals nRand changed. FAKEMATCH #1689 stays, for the
constant-first order alone (Android has `(... & 3) == 0`). `!(0 != (...))` matches too; Android's order is 1570 bytes off.

**Learned:** the lever behind Resolutions (745920, symptom 2026-11-17-0038-*) works on a call result too: constant-first keeps
cl 13 from folding the mask into `test al, 3`, so the int is masked and the byte tested, with no local. A sweep of every flag
test and NULL/0 compare in the remaining drafts, one flipped at a time, closed none (in cl 13's drafts nothing changed or it got
worse; in VC6's, 7c9680 went from 151 to 149 masked instructions at best).

**Next:** other FAKEMATCHes standing in for a narrowed mask: #2625's IsWeaponFlagSet callers and #2637's shade bit.
