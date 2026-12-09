# A goto to a return after an else arm's block lays that block out after a later loop

Family: flow

**Symptom:** a block that ends in a shared `return NULL` (it falls into `xor eax, eax` and the epilogue) sits in the
middle of the function, right after a later loop's exit `jmp`, and the tests that reach it come much earlier. The
random test before it is `jne` to that return and falls into the main body. Ours lays the return and epilogue out
right after that test's jump (`pull L<ret> after jmp@<test>`) and puts the block after them with its own `jmp` back.

**Try:** have the `if (x) return NULL;` before the block jump to a label on the block's `return` instead
(`if (x) goto ReturnNull; } else { <block> ReturnNull: return NULL; }`). Before the layout pass the test is then
`jcc ret; jmp main` with the block between it and the main body, so the late layout pass pulls the main body up to
the first unconditional `jmp` (the loop's exit) behind the test, and the block goes after that `jmp`; at the block's
own `jmp`, the shared return and epilogue are pulled behind it. Android's `return NULL` there pulls the return first.
Matched 68dc60 `CTaskComplexKillCriminal::CreateFirstSubTask` (tagged FAKEMATCH #2787), with libGTASA's columns
moving its last `if (pPed->m_pMyVehicle && ...)` out of the if above it (depth 1 at TaskPolice.cpp:1721). Check the
pre-layout order by patching out C2's call to the layout pass (10756f31, `push esi; call 10761e35`).
