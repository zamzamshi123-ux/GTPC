# Two copies of a tail, scheduled differently, are two copies in the source

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: flow

**Symptom:** the original ends one arm of a long `if`/`else` with its own copy of the function's last statements and the
return, where the draft jumps to the single copy after the `else`. The two copies in the original aren't the same code:
`C3dMarkers::PlaceMarker` (725120) loads normalY, normalX, normalZ in the first and normalX, normalY, normalZ in the
second, and with the statements written once cl made no copy here: the arm ended in a `jmp` to the single one.

**Try:** write the statements at the end of that arm too, with their `return`: the first arm ends
`m_normal.x = ...; m_normal.y = ...; m_normal.z = ...; m_bIsUsed = true; return pMarker;` and the same four stores
follow the `else` ahead of the function's own `return pMarker`. Each copy is then scheduled with its own block, as in
the original. Three more forms of the same function's returns, each read off the original's code:

- a `return` laid out right after a chain of type tests, with the code the tests guard ahead of them, is an early
  `if (nType != A && nType != B ...) return NULL;` (or `!(... || ...)`, which gives the same code), not Android's
  `if (nType == A || ...) { ... }` round the rest: with that the tests fall into the guarded code and the failed test
  jumps to the function's end;
- a failed search whose exit returns the register (`je` to the last `mov eax, esi`) is `return pMarker;` there. With
  `return NULL;` cl returns a zero of its own (40 lines of an aligned diff, and 10 instructions shorter);
- a value stored by each arm of nested tests (`mov [esi+5Bh], al` twice, then `mov [esi+5Bh], cl`) is assigned to the
  member in each arm, with an `else` for the plain copy, not worked out into the parameter and stored once after them.
