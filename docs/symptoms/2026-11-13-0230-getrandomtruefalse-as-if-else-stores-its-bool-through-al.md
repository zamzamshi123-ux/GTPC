# GetRandomTrueFalse as an if and else stores its bool through al; as a ternary, in memory or another register

Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-14.

Family: calls

**Symptom:** a bool from `CGeneral::GetRandomTrueFalse()` stored straight into a variable, where the original has
`call rand; cmp eax, 3FFFh; setl al; mov [dest], al` and yours `setl byte ptr [dest]` (one byte shorter, every later
jump off by one) or `setl cl; mov [dest], cl`. `Process_DW_PlaneSpotterCam` (51c250, `gbFOVZoomPlaneSpotter = ...`,
461 bytes) and `Process_DW_HeliChaseCam` (51a740, `pS->gZoomBackOut = ...`, 2 bytes) were drafts this way. No caller form
moved it (`? true : false`, if/else, a local, `!!`, `!= false`, the comparison written out, bool8).

**Seen:** the inline's body decides, measured with full builds against main's exe:

| `GetRandomTrueFalse`'s body | the two Camera stores | other functions that change |
|---|---|---|
| `return rand() < RAND_MAX / 2 ? true : false;` (main) | `setl [mem]` / `setl cl` | - |
| `if (...) return true; return false;` | `setl al; mov` (both match) | ChoosePoliceCarModel, SetupHousePeds, Stats and PedGroup pads |
| `if (...) return true; else return false;` | both match | ChoosePoliceCarModel, SetupHousePeds, PedGroup pad |
| the if with the test inverted | both match | as the if/return |
| a local bool from the ternary, returned | no | SetupHousePeds, CEntryExitManager::AddOne |
| the ternary inverted (`>= ... ? false : true`) | no | none |
| a bare comparison | - | link fails: Fire.cpp calls an out-of-line copy |

With the if forms a caller that uses the result as a number tests the bool again: `CCarCtrl::ChoosePoliceCarModel`
(421980) gets `setl al; test al, al; setne cl` before `add ecx, 1B0h` where the original has `setl cl`, for Android's
`return CGeneral::GetRandomTrueFalse() ? 433 : 432;` (32 bytes). Written `if (...) return 433; return 432;` it matches;
`InteriorGroup_c::SetupHousePeds` (5965e0) likewise matches with `else if (...) numPedsToCreate = 3; else ... = 4;` and
not with `? 3 : 4` (301) or Android's `4 - CGeneral::GetRandomTrueFalse()` (304). The if/else body is in General.h now;
the two callers are FAKEMATCH #2103.

**Try:** where a stored random bool goes through `al` in the original, the if/else body is already the one in General.h.
Where a ternary on the result loses a `setcc` straight into a sum, write the caller's choice as an if/else and tag it with
#2103, which asks for one body that gives both.
