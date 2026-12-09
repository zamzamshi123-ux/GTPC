# With two equal-length names, a compare's column tells its operand and its constant tells the name, not the compare order

Family: flow

**Symptom:** a test `x == A || x == B` on one value, where clang's code compares B first, and Android's text has
`B || A` (as numbers), so ours (`A || B`) looks like the wrong way round. cl keeps such pairs in source order
([11-20-1526](2026-11-20-1526-cl-keeps-the-source-order-of-same-value-tests-chained-assignments-constant-stores-and-an-x87-copys-store.md)),
so the order matters.

**Try:** don't take the order from clang's code; take the compare's column. In `CAutomobile::UpdateMovingCollision`
(6a1460, Automobile.cpp) libGTASA compares 544 (`MODEL_FIRELA`, `cmp.w r1,#0x220`) first and 524 (`MODEL_CEMENT`,
`cmpne r0,#0x20c`) after it, and Android's text is `GetModelIndex() == 544 || GetModelIndex() == 524`. But the 544
compare's row is 1253:41, the second `GetModelIndex()` call's column at one tab, so 544 is the second operand's
constant. `MODEL_CEMENT` and `MODEL_FIRELA` are both 12 characters, so swapping them doesn't move any column and
the column can't be read as a length; it says only which operand the compare belongs to, and the constant in it says
which name that operand has. Ours fits and was left (aud8, #3609, not measured under cl):

```cpp
    if (GetModelIndex() == MODEL_CEMENT || GetModelIndex() == MODEL_FIRELA)
```
