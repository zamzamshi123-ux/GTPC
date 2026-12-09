# A pointer declared at the DWARF's later line instead of the top took another frame slot in FindWeaponLockOnTarget

Family: locals

**Symptom:** libGTASA's DWARF declares two locals further down than ours (after an early-return block), ours
declares them at the top and assigns them there, and moving both declarations to the DWARF's lines looks like a
byte-neutral scope change.

**Try:** move each one alone and measure; one moved free and one didn't. In `CPlayerPed::FindWeaponLockOnTarget`
(60dc50, PlayerPed.cpp) the DWARF has `pTargetEntity` at 2584 (2584:11, the name's column, so
`CEntity *pTargetEntity = NULL;` there) and `fTargetValue` at 2585 (2585:8). lhd2 (#3607) found:

- `float fTargetValue = -10000.0f;` at 2585, in place of the top declaration and the later assignment: same bytes,
  landed.
- `CEntity *pTargetEntity = NULL;` at 2584, in place of `pTargetEntity = 0;`, and no declaration at the top: 4 bytes
  differ at +3b4, `[esp+0x18]` where PC has `[esp+0x24]`, with or without fTargetValue moved too. Ours stays, listed
  as cl-needs-ours on #3403:

```cpp
bool CPlayerPed::FindWeaponLockOnTarget()
{
    float fWeaponRange;
    CEntity* pTargetEntity = NULL;
    ...
    pTargetEntity = 0;
    float fTargetValue = -10000.0f;
```

What differs between the two moves is that this one also takes away the top `= NULL` store. cl packs slots by
size, references and lifetimes, not declarations
([11-13-0628](2026-11-13-0628-stack-slots-are-packed-by-size-references-and-lifetimes-not-declarations.md)), so that
store is the likely cause; it wasn't measured apart. r15c's slots follow the
declaration order instead ([11-20-1318](2026-11-20-1318-under-r15c-a-locals-stack-slot-follows-its-declaration-so-a-name-swap-needs-the-declarations-swapped-too.md)).
