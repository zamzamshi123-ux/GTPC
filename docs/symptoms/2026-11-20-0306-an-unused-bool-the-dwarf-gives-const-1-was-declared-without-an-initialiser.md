# An unused bool the DWARF gives const 1 was declared without an initialiser

Family: locals

**Symptom:** libGTASA's DWARF declares a flag our text lacks, with a single `DW_AT_const_value` of 1, and Android's text
sets it to true and never reads it. Adding it as `bool x = false;` with Android's `x = true;` stores keeps cl 13's
bytes, but under r15c it gives a location list `=0 =1`, not libGTASA's const 1.
CMenuManager::CheckCodesForControls (57db20, Frontend_PC.cpp): `EnterSettingPart` (dwt3, #3530).

**Try:** declare it with no initialiser and keep only the true stores: r15c then gives const 1, as libGTASA has it, and
cl's bytes are the same either way. A const 1 says the flag only ever held 1; a declared `false` would be a 0 the list
shows. #3530 landed it so, with the other three unused counts as `= 0` (the DWARF's const 0):

```cpp
// unused: libGTASA's DWARF declares the three counts (const 0) and EnterSettingPart (const 1: set, never cleared or
// read, so no initialiser). Where it's set is Android's reading; the DWARF shows only its value
int NumOfKeyBoardSettingsAlreadyFound = 0;
int NumOfMouseSettingsAlreadyFound = 0;
int NumOfJoySettingsAlreadyFound = 0;
bool EnterSettingPart;
```

The stores go where Android sets it, but the const_value can't show where: one value for the whole function places
nothing (decompiling.md's line-0 note,
[11-15-1519](2026-11-15-1519-what-libgtasas-location-lists-settle-and-what-they-dont.md)). A flag with a location list
`=0 =1` is the other case, a `FALSE` store or initialiser and a `TRUE` later, whose ranges place both stores
([11-20-0306](2026-11-20-0306-a-constant-range-that-starts-after-the-declarations-with-a-line-0-row-is-a-statement-not-initialisers.md)).

Where Android's text never assigns the local, the constant is its initialiser instead
([11-21-1657](2026-11-21-1657-an-unused-locals-constant-dwarf-location-is-its-initialiser-when-nothing-else-assigns-it.md)).
