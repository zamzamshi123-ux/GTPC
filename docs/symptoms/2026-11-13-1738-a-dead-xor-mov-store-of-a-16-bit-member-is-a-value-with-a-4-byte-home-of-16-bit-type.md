# A dead `xor r, r; mov r16, [m]; mov [esp+N], r` is a 16-bit value with a 4-byte home, not an int

Folded into docs/decompiling.md#dead-stores-and-copies on 2026-11-15.

Family: locals

**Symptom:** the original stores a zero-extended 16-bit member into a stack slot nothing reads, with `xor edx, edx;
mov dx, word ptr [eax + 22h]; mov dword ptr [esp + 58h], edx`, and the draft has no store at all.
`CTaskComplexKillCriminal::CreateFirstSubTask` (68dc60) on the path where the criminal isn't a mad driver, and
`CWorld::TestForBuildingsOnTopOfEachOther` (563950) once per outer entity, are the only two places in the exe that
zero-extend `m_nModelIndex` into a stack slot. Steam's VC10 build of 68dc60 has the store too (`movzx eax, word ptr
[eax + 22h]` then `mov [ebp + 8], eax`), so it's in the source.

**Try:** cl 13 at the game's flags writes `xor`/`mov r16` only for a 16-bit value that has a 4-byte home: a `uint16`
argument (`xor ecx, ecx; mov cx, [eax+22h]; push ecx` for `GivePlayerGoodiesWithPickUpMI`, or the argument slot of a
tail call) or a `volatile uint16` local, which it stores as a dword. An int32 of any kind, `volatile int32 m =
(uint16)e->mi`, an inline getter returning `uint16`, or a `uint16` temporary assigned to an int32, gives `movzx` instead;
a dead int-to-float conversion, dead `int` locals, an empty switch, a local array with a constant index, and a
variadic or empty inline taking the value all leave nothing. In 68dc60, `{ volatile uint16 nModel =
m_pCriminal->m_nModelIndex; return NULL; }` gives the original's three instructions and register, but not its block
layout, and in 563950 a volatile in the inner loop is stored every time round where the original stores once ahead of
it, so a volatile isn't the original's form in either. What is known: the dead value was 16-bit typed with a 4-byte home,
which points at a parameter of something inlined or a call the compiler dropped late.
