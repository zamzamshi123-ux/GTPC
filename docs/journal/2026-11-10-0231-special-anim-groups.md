# CTheScripts's special anim group list (#58)

**Done:** `InitialiseSpecialAnimGroupsAttachedToCharModels` (`474730`) and
`AddToListOfSpecialAnimGroupsAttachedToCharModels` (`474750`), from Android's script12.cpp, into script12.cpp: they
sit between its `InitialiseSpecialAnimGroup` and `ScriptAttachAnimGroupToCharModel`, though functions.csv files them
under script5.cpp. The crack moved both, so they're equivalent: padding and a swapped base and index in the `strcpy`.

**Learned:** `AddToList...` only stores `loop`'s stack slot before `or edx, -1`, as the original does, with
`free_index = -1` in the `for`'s initialiser after `loop = 0`. Declaration order, a separate assignment and swapped
comparison operands made no difference. It's a FAKEMATCH (#1400).
