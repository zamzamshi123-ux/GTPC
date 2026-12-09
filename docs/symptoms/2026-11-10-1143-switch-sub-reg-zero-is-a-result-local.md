# `xor edx, edx` then `sub ecx, edx` ahead of a switch is a result local set to 0

Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.

Family: flow

**Symptom:** a switch on cases 0 and 1 starts with `xor edx, edx` / `sub ecx, edx` where ours has `sub ecx, 0`, and the
default is `mov eax, edx` at the end where ours is `xor eax, eax`. `CShopping::GetExtraInfo` (49ade0) did this with
`switch (index) { case 0: return a; case 1: return b; } return 0;`.

**Try:** a result local set to 0 after what comes before it, assigned in each case with `break`, and returned at the end:

```cpp
int32 item = FindItem(key);
int32 result = 0;
switch (index) { case 0: result = ...extra1; break; case 1: result = ...extra2; break; }
return result;
```

Declared ahead of `item` it doesn't work: the 0 goes in another register before the inlined loop, with a `push edi`.
VC10 gave Steam's bytes for both versions of the function the same way, so Steam's diff showed it was the source.
