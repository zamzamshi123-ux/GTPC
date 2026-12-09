# CShopping::GetExtraInfo matches

`GetExtraInfo` (49ade0) was a draft that #1491's run listed as "both differ": cl 13 and VC10 gave the same wrong form,
`sub ecx, 0` and `xor eax, eax`, where the compact exe and Steam both keep the 0 in edx. That pointed at the source,
not at either compiler. A result local set to 0 after `FindItem`, assigned in each case, gives both: cl 13 matches the
compact exe byte for byte (SecuROM moved it, but re-encoded it as cl had it), so it's accepted as matching, and VC10
matches Steam's 4a0d60. The draft's comment said a result local had been tried; the order of the two declarations is
what decides it (`docs/symptoms/2026-11-10-1143-switch-sub-reg-zero-is-a-result-local.md`).

`IsValidModForVehicle` (49b010, equivalent) stays as it is. VC10 puts its `return true` blocks elsewhere than Steam.
Splitting the stereo test into nested `if`s gets the false paths right (they go to the shared end) but not the two
`return true` blocks, and `return cond;`, a combined inner test and an `else` around the last loop were worse.
