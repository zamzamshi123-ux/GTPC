# A jump table from zero needs the low cases with a return of their own

Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.

Family: flow

**Symptom:** the original's switch indexes its jump table straight from the value (`cmp eax, 6; ja default;
jmp [eax*4 + table]`) and the table's first entries point at the same block as the default; ours subtracts the lowest
case first (`add eax, -2; cmp eax, 4`) and has a shorter table.

**Try:** give the low values cases of their own, with their own copy of the default's statement. Listing them on the
default arm (`case 0: case 1: default: return x;`) folds them into the default and changes nothing; `case 0: case 1:
return x; default: return x;` keeps them in the table, and cross-jumping then merges the two returns into the one block
the original has. CCarAI::FindPoliceCarMissionForWantedLevel (41c9d0), whose Android version has no WANTED_CLEAN or
WANTED_LEVEL1 case.
