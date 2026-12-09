# A bool kept on the stack is set, and the loop left

Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.

Family: locals

**Symptom:** the original stores a `false` byte to the stack before a loop (`mov byte ptr [esp + 13h], 0`) and returns it
after the loop (`mov al, [esp + 13h]`), while its success path returns `mov al, 1` straight away; cl folds the bool and
puts the function's early `return false` at the end, shared with the loop's. `CEventDamage::AffectsPedGroup` (`4b38d0`,
#36), from Android's loop with `return true;` inside and `return false;` after it.

**Try:** `bAccept = true; break;` in the loop and `return bAccept;` after it, which matched. Android's DWARF has the
`bAccept` local with no location, which is the clue.
