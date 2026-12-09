# A limit whose arms each store to the member keeps the limited float in memory, and moves registers far away

Folded into docs/decompiling.md#floats on 2026-11-14.

Family: floats

**Symptom:** a float local the original keeps in memory all through (stored and loaded straight back, `fstp [x]` /
`fld [x]` / `fcomp`, zeroed with `mov [x], 0`) is on the x87 stack in the draft, another value the original keeps on
the stack (a vector's x across a join, loaded on each edge) is in memory, two limits come out with `maxAccel` and the
value the other way round, and two integer registers are swapped from the function's first lines. In
`CTaskSimpleSwim::ProcessControlInput` (688a90): `moveBlendRatio` on the stack through the 2-player block and the
stick branch, the stick's x in memory, pPlayerPed in edi and pPad in ebp for the original's ebp and edi. The tell is in
the limit's two arms: one is `fadd [ecx + 14h]` onto `maxAccel` and a store, the other an integer copy of the local
(`mov edx, [esp + 30h]` / `mov [ecx + 14h], edx`).

**Try:** write the limit as an if and else that each store to the member, not as an assignment to the local and one
store after it:

```cpp
if (moveBlendRatio - pData->m_moveBlendRatio > maxAccel)
    pData->m_moveBlendRatio += maxAccel;
else
    pData->m_moveBlendRatio = moveBlendRatio;
```

for Android's `if (...) moveBlendRatio = pData->m_moveBlendRatio + maxAccel; pData->m_moveBlendRatio = moveBlendRatio;`.
The assignment gives the local another definition; why that puts the rest of it on the x87 stack wasn't worked out from
the log (the x87 lines name most of the ranges involved only as `tv<n>`), only measured. Both of the function's limits needed it
(one alone left 78 and 1104 bytes of 1129; both left 15), and `PlayerControlFighter` in the same file has the same
form for its fight movement. The integer copy in one arm is the thing to look for: a float assigned from a local that's
in memory is copied through an integer register, and a value that was just computed never is.
