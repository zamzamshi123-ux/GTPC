# One assignment fewer of a constant frees its register for another constant

Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.

Family: locals

**Symptom:** the original keeps a mask in a callee-saved register for the whole function (`mov ebx, 100h` once, then
`test [ebp + 46Ch], ebx` for every `m_nPedFlags.bInVehicle` test) and stores a task number to its slot as an immediate
(`mov [esp + 10h], 3E8h`), where ours tests the flag with `mov eax, [ebx + 46Ch]; test ah, 1` or `mov eax, 100h; test
eax, ecx`, keeps the task number in a register (`mov ebp, 3E8h`, then `mov [esp + 10h], ebp` and `cmp eax, ebp`), and
pPed sits in ebx instead of ebp. Every other instruction is the same. Seen in
`CTaskComplexKillCriminal::ControlSubTask` (68e950, TaskPolice.cpp).

**Try:** count the source's uses of each constant. cl gives a register to the constant used most; ours had
`newTaskType = TASK_COMPLEX_KILL_PED_ON_FOOT` in two `else` arms of one `if`, where the original's asm stores 3E8h once,
at the start of the outer arm, before the partner test (`test [edi + 46Ch], ebx; mov [esp + 10h], 3E8h; jne`). Writing
the default once at the top of that arm and dropping the two `else` arms (the fourth pass's U5 shape, a value set at
the start of the arm) gave 0x100 the register, pPed ebp and the original's code from there on (3378 to 157 bytes with
the other fixes).
