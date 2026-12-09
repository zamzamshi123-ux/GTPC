# A uint16 local tested to pick between equal values keeps a dead store with no flag

Family: locals

**Symptom:** the original stores a zero-extended 16-bit member it never reads (`xor edx, edx; mov dx, [eax + 22h];
mov [esp + 58h], edx`, in a dead argument's slot, right before a `return`), as in
`CTaskComplexKillCriminal::CreateFirstSubTask` (68dc60, FAKEMATCH #2787), where a false flag's block (the 604500 lever)
was the only known source, and a `goto` was needed besides to lay the store-and-return block out after the partner loop.

**Try:** a live variable given the same value on both sides of a test of the local keeps the store too:
`uint16 mi = m_pCriminal->m_nModelIndex; if (mi == 0) bProbabilityOfChase = 1; else bProbabilityOfChase = 1;`, or
`bProbabilityOfChase = 1; if (mi > 100) bProbabilityOfChase = 1;`. The test and the arms die late and `mi` is left
as a store with no lifetime. With an `int32` local it's a `movzx` (1430 bytes off), with the member read directly or
the local unused nothing is stored. In 68dc60 the layout needed no `goto` either once the else arm sets
`bProbabilityOfChase` to nonzero and one `if (bProbabilityOfChase != 0) return NULL;` follows the if/else (the
form with a `return NULL` in each arm is 1689 bytes off). The local and its test are invented text (Android has neither), but the shape is one statement where the flag's
block was, and the `goto` is gone; 68dc60 uses it (still tagged). It says the original's 16-bit home may be a plain
local whose only reader was folded away, not a debug block.
