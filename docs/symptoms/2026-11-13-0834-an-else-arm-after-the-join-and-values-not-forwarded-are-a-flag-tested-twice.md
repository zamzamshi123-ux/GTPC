# An else arm laid out after the join, with its values worked out ahead of their uses, is a flag tested in a second if

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: flow

**Symptom:** an `if`/`else` whose arms both end in the same join, where the original has one arm in line, the join and
the code after it up to the next unconditional jump, and only then the other arm, which jumps back to the join; both
tests of the condition jump to that far arm. And in the far arm the original works two locals out first (one stays on
the x87 stack, one is stored) and only then the products that use them, where cl here folds each into its one use.
Reordering the arms, negating the test, `||` against `&&`, a flag set and tested straight away, and the join's code
copied into both arms all give the source's order. `CCam::Process_Rocket` (511b50), 724 bytes: the mouse arm of its
input code sat after the Alpha clamp's first arm, and three stack slots were each other's.

**Try:** two `if`/`else` statements, the first reading the inputs and setting a flag, the second turning them into the
results on that flag:

```cpp
bool bUsingMouse = false;
if (vecMouseMovement.x != 0.0f || vecMouseMovement.y != 0.0f)
{
    bUsingMouse = true;
    fStickX = vecMouseMovement.x * -3.0f;
    fStickY = vecMouseMovement.y * 4.0f;
}
else
{
    fStickX = -CPad::GetPad(0)->SniperModeLookLeftRight(pPed);
    fStickY = CPad::GetPad(0)->SniperModeLookUpDown(pPed);
}

if (bUsingMouse) { /* the mouse's offsets */ } else { /* the stick's */ }
```

The optimiser threads the flag away, so no instruction of it is left, but the blocks keep the shape it had: the
mouse's two halves are joined behind a jump, the layout pass pulls the stick's second half and the join up to the
stick's first half, and the mouse arm ends up after the next unconditional jump. The locals were assigned in another
block than their uses when values were forwarded, so they stay variables. That one change took the function from 724
bytes to the mouse arm's last three instructions and one stack slot, and it then showed what the rest was:

- `fst [scale]; fmul accel; fmulp` (the scale first, the stick value last) where a named `fFOVScale` gave `fld accel;
  fmul [scale]`: the `commute` log ranks a global above a named local numbered below 32, so the scale was no named
  local but the expression written out at each use, `fStickX * (FOV * 0.0125f) * accel`, which cl computes once.
- the frame (`fStickY`, the scale, `fStickX` from the lowest slot up) needs the scale's slot to have more references
  than `fStickX`'s four: one temporary for the expression in both arms has six, a named local in each arm three.

`Process_1rstPersonPedOnPC` (50eb70) has the same input code and went from 778 bytes to 46 with it, and to 37 with
`fStickX` and `fStickY` given their zeros at the top of the ped block: declared at the input code C2 numbered them past
the first pool of 31, above the globals, and the mouse arm's products took them ahead of the accelerations.

The evidence that it's a flag and not a `goto`: both tests jump to the far arm (a plain `if (a || b)` falls into its
first arm from the second test), and the far arm's values aren't forwarded.
