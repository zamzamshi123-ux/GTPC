# CWeaponInfo::IsThrowWeapon (492c80) matches, but WeaponInfo.h has no room for it

Family: calls

**Symptom:** script9.cpp's first copy, 492c80 (`mov eax, [ecx+18h]; shr eax, 8; and al, 1`), is libGTASA's declared but
never-defined `CWeaponInfo::IsThrowWeapon` (WeaponInfo.h:351), and `bool IsThrowWeapon() { return
IsWeaponFlagSet(WEAPONINFO_THROW); }` in the class, called by COMMAND_TASK_SHOOT_AT_COORD (Android's text tests
`m_nFlags & WEAPONINFO_THROW` there), matches the copy and ProcessCommands1600To1699 both. The `and al, 1` comes from
IsWeaponFlagSet's `? true : false` inlined into it: `(m_nFlags >> 8) & 1`, with or without casts, and `!= 0` give
`and eax, 1`, and the signed shifts give `sar`. But the full build then fails in PedGroup.cpp's 5f8180: its
`CTaskComplexSequence` constructor goes from 7 to 10 mod 64 (`il-dump.py`). A body-less `bool IsThrowWeapon();` costs 1
(to 8) and still fails it; the unused bitfield union around `m_nFlags` (not in the DWARF) is worth 22, so taking it out
doesn't pay for it either.

**Try:** nothing found yet: WeaponInfo.h needs a change that's net zero ahead of 5f8180's key symbol. For the cost table: a
body-less member with no parameters costs 1 symbol (one with an unnamed parameter 2, an in-class inline 3).
