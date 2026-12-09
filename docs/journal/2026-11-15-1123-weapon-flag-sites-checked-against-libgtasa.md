# 2026-11-15: #2620's weapon-flag sites checked against libGTASA's rows

**Done:** #2620 left seven `WEAPONINFO_AIMWITHARM` tests on `IsWeaponFlagSet` where Android's text has
`m_nFlags & WEAPONINFO_AIMWITHARM`: three in `CCam::Process_AimWeapon`, two in `CPlayerPed::DoesPlayerWantNewWeapon`, one
each in `CanIKReachThisTarget` and `CTaskSimpleJetPack::ProcessControlInput`. They're now tagged FAKEMATCH (#2625).

**Learned:** libGTASA's rows show the raw `&` at every one of them: each test is on the .cpp line, with no
`WeaponInfo.h` row, while an inlined `IsWeaponFlagSet` leaves one (`MakeChangesForNewWeapon`, `WeaponInfo.h:313:46`).
PC's bytes (`shr; test dl, 1`) need a bool. Android's form, `== 0`, `!(... != 0)` and the bit-field are all 81 bytes off in
`CanIKReachThisTarget`, and `!(bool)(...)` is 4 bytes off.

**Next:** #2625 needs a form that libGTASA's rows back and that makes the bool on PC, perhaps a PC-only inline or macro.
