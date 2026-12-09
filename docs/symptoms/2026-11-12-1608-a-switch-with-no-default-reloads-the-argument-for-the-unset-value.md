# A switch with no default leaves the local unset, and cl reloads an argument for it

Folded into docs/decompiling.md#the-block-layout on 2026-11-15.

Family: flow

**Symptom:** a `switch` on an argument, dispatched with `sub eax, n; je; dec eax; jne`, has a block of its own for the
values no case takes: `mov eax, [esp + 4]` (the argument again), then the function's common tail (`add eax, 45h; ret`).
Yours switches on a copy (`mov ecx, eax; sub ecx, n; ...`) and the no-case values jump into another arm's tail, with the
argument still in `eax`. `CWeaponInfo::GetSkillStatIndex` (743cd0, #331) was 40 bytes off that way, written with
`default: nWeaponIndex = WeaponType; break;`, through several passes.

**Cause:** the original has no `default`. Every weapon the function's range test lets through has a case, so the
local is never set on that path, and cl gives the undefined value the argument's home slot, reloading it from there:

```cpp
int32 nWeaponIndex;

if (WeaponType > WEAPONTYPE_M4)
{
    switch (WeaponType)
    {
    case WEAPONTYPE_TEC9:
        nWeaponIndex = WEAPONTYPE_MICRO_UZI - WEAPONTYPE_PISTOL;
        break;
    case WEAPONTYPE_COUNTRYRIFLE:
        nWeaponIndex = WEAPONTYPE_SNIPERRIFLE - WEAPONTYPE_PISTOL;
        break;
    }
}
else
    nWeaponIndex = WeaponType - WEAPONTYPE_PISTOL;

return nWeaponIndex + 69;
```

It matches with the cases in either order, and with the constants written as `6` and `12`. A `default` that sets the
local to the argument, a `default` that returns, the argument reassigned in the cases, or the local initialised up front
all keep a copy in `ecx` (33 to 50 bytes).

**Try:** where an arm the original has for a switch's other values just reloads an argument (or reads something that's
never written on that path), take the `default` out and leave the local unset there.
