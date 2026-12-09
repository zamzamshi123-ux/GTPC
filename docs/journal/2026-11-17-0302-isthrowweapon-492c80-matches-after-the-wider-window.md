# 2026-11-17: CWeaponInfo::IsThrowWeapon (492c80) matches, now that 5f8180 has room

**Done:** 492c80 matches and is accepted as `CWeaponInfo::IsThrowWeapon`. WeaponInfo.h gets Android's bodyless declaration,
script9.cpp defines it `inline` (`return IsWeaponFlagSet(WEAPONINFO_THROW);`), and ProcessCommands1600To1699's
COMMAND_TASK_SHOOT_AT_COORD test calls it in place of `IsWeaponFlagSet(WEAPONINFO_THROW)`. FAKEMATCH #2994, for where the
body is. The full build matches.

**Learned:** symptom 2026-11-17-0031 had this blocked on PedGroup.cpp's 5f8180 (a bodyless member costs 1 symbol ahead of
CTaskComplexSequence's constructor). Since #2989 that window is six wide with room for +3, and the declaration fits. An in-class
body still doesn't: it moves three functions in other units (Process_DW_HeliChaseCam 51a740 by 4 bytes,
GetControllerSettingTextKeyBoard 52fe10 by 3, ConstructStatLine 55a780 by 3), so the body stays in script9.cpp. All nine of
Android's CWeaponInfo declarations that ours lacked, added at once, moved ProcessArrestCamOne (518500) as well, before #2989.

**Next:** 588800 (hud.cpp, a free function under FAKEMATCH #2917) is Android's `static bool IsWeaponAGift(eWeaponType)` in the
same class, used by CHud::DrawWeaponAmmo's `type < WEAPONTYPE_DILDO1 || type >= WEAPONTYPE_GRENADE` test (hud.cpp:543 (at 2be6020b1)). Measured on
top of this: declared `static RwBool IsWeaponAGift(eWeaponType);` (the copy returns `mov eax, 1` / `xor eax, eax`, so PC's
type is 32-bit where Android's is bool; `bool` gives `mov al, 1`), defined inline in hud.cpp and called there as
`!CWeaponInfo::IsWeaponAGift(...)`, the copy and DrawWeaponAmmo both match. But the full build moves the same three functions as
an in-class IsThrowWeapon body (51a740, 52fe10, 55a780: 10 bytes), so it isn't committed: those three have room for at
least 1 symbol and fewer than 3 (2 wasn't measured).
