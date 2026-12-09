# MIN with the constant first compares with `jbe`

Folded into docs/decompiling.md#cmathsmin-and-max on 2026-11-14.

Family: flow

**Symptom:** an unsigned clamp the original writes as `cmp eax, 12Ch; jbe; mov eax, 12Ch` comes out with `jb` from
`MIN(x, 300)`, so a draft keeps a local and an `if (x > 300) x = 300;` for it, where the original's DWARF has no such
local (`CTimer::UpdateVariables`, 5618d0: only `millisecondsElapsed` is declared, and the clamp is in line 377's `+=`).

**Try:** the macro the other way round, `MIN(300, x)` (`300 < x ? 300 : x`): the test is then `x > 300`, which cl
gives as `jbe` over the store, the original's code with no local. Both spellings are the same value for integers, so
cl keeps whichever comparison the source has.
