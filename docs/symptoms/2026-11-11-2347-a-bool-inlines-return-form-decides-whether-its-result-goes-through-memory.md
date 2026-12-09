# A bool inline's return form decides whether its result goes through a register or memory at the call site

Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-15.

Family: calls

**Symptom:** a call site of `CGeneral::GetRandomTrueFalse()` needs a local to come out right: the original stores the
`setl` result in a stack byte and pushes the dword (`mov [esp+4], dl; mov eax, [esp+4]; push eax`,
`Interior_c::Shop_PlaceFixedUnits` 59a030, #544), or does the `setl al; movzx edx, al` before loading the next
operand (`CHeli::TestSniperCollision` 6c6890, #1793), where Android's straight call gives `push edx` or loads the
operand first.

**Seen:** with Android's call sites, General.h's `return GetRandomNumber() < RAND_MAX / 2;` as
`if (...) return true; return false;`, as a bool local set in an if/else and returned, or as
`bool bResult = ...; return bResult;` matches both; `? true : false` and a `bool8` return type don't. None of them is
safe yet: the if/return form moves `CGameLogic::Update` (442ad0), `InteriorGroup_c::SetupPaths` (595590) and
Camera.cpp's run from 420da0 (plus the Stats.cpp and PedGroup.cpp pads), and the local form entryexits.cpp's run from
43ee60, Update and SetupPaths. So the body form is a lever on every caller at once
([2026-11-11-2133](../decompiling.md#floats-floats)): look at what those three need under
it before taking it.

**Update (2026-11-12, fm12):** on current main the if/return and bool-local forms move different functions: both break
the ternaries `return CGeneral::GetRandomTrueFalse() ? 433 : 432;` in `CCarCtrl::ChoosePoliceCarModel` (421980, 32
bytes: `setl al; test al, al; setne cl` where the original folds to `setl cl`) and `numPedsToCreate =
GetRandomTrueFalse() ? 3 : 4;` in `InteriorGroup_c::SetupHousePeds` (5965e0, `setl; neg; sbb` against `setge cl; add
ecx, 3`), the if/return form also flips the #1259 and #1602 pads. Of sixteen bodies tried at those two sites,
Shop_PlaceFixedUnits (#544), TestSniperCollision (#1793) and `CFireManager::Update` (53af00, #1261) with Android's calls:
every form that keeps the ternaries (the bare comparison, parentheses, `!(>=)`, `!!`, `!= 0`, `? 1 : 0`, an int local)
leaves #544 and #1793 off, and every form that fixes those two breaks the ternaries. But `return ... ? true : false;`
and `return (bool)(...);` keep the ternaries and make Fire.cpp's `dot > 0.2 || CGeneral::GetRandomTrueFalse()` inline as
the original does (318 bytes off with the bare comparison, which calls an out-of-line copy there), so the ternary is now
General.h's form: the full build matches with it and Fire.cpp's written-out comparison gone. #544 and #1793 still want
something at their own call sites.
