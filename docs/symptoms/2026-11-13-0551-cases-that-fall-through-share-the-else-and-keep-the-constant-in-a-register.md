# Cases that each test the same thing and share one else fall through into each other

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: flow

**Symptom:** three cases of a switch each start with the same test against a constant (`cmp [esi + 24h], edi; jne`),
all three `jne`s go to one block that only the last case could fall into, and the constant sits in a callee-saved
register loaded before the jump table (`mov edi, 0BFh`), while a fourth case further down compares the same member with
the immediate. Android's text has each case complete, `if (a == K) x = 1; else if (side...) x = side; break;`, which
gives three compares with the immediate, the register saved only round its one other use (so every stack offset after
it differs by 4), and two other locals in each other's registers. Adding a fifth compare with the constant doesn't give
the register, and neither does any order of the cases. `CTaskSimpleGangDriveBy::LookForTarget` (627600), the three side
styles' test of `m_nRequiredAnim == ANIM_STD_NUM`: 131 lines of diff.

**Try:** let the cases fall through, each with its own test and a `break` inside it, and the shared code after the
last one's:

```cpp
case DRIVEBY_START_FROM_LHS:
    if (m_nRequiredAnim == ANIM_STD_NUM) { nChosenFireDirection = 1; break; }
case DRIVEBY_START_FROM_RHS:
    if (m_nRequiredAnim == ANIM_STD_NUM) { nChosenFireDirection = 3; break; }
case DRIVEBY_AI_SIDE:
    if (m_nRequiredAnim == ANIM_STD_NUM) { ... }
    else if (nChooseSide == 1) ...
```

cl threads the first case's failed test past the next two (their outcome is known on that path) straight to the else,
so each case keeps one compare and one `jne` to the same block, and with the three compares on one path the constant
gets its register: 131 lines to 2. So a shared else block that no source `else` could reach from every case that jumps
to it, and a constant in a register for only some of its uses, both say the cases weren't written apart. The same
function's `nChooseSide == 1 || nChooseSide == 3` had to be two ifs as well (`== 1`, then `== 3`, each assigning
`nChooseSide`): the original assigns the constant 1 after the first test and the variable after the second, which `||`
doesn't give (one shared `mov al, cl`).
