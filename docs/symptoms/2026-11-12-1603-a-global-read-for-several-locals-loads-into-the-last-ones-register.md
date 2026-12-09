# A global read for several locals is loaded into the register of the one initialised from it last

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** a loop over a global count has the original's instructions with two callee-saved registers swapped: the
original keeps the counter in `ebx` and the running total in `edi` (`push ebx; mov ebx, [count]; push edi; xor edi,
edi; test ebx, ebx`), and yours the other way round (`push ebx; push edi; mov edi, [count]; xor ebx, ebx`). Declaring
the total or the counter first changes nothing. `GetTexturePoolsMemoryUsed` (730660, #321) was 11 bytes off that way
through several passes, written as `RwInt32 i = gNumTexturePools; if (i != 0) { pPool = &gTexturePools[i]; do ...`.

**Cause:** when the global is read for more than one local, cl loads it once and loads it straight into the register of
the local that's initialised from it last, copying it for the others. With the counter initialised last it is the
load's register (`ebx`), and the total takes `edi`:

```cpp
RwInt32 total = 0;
if (gNumTexturePools != 0)
{
    D3DTexturePool *pPool = &gTexturePools[gNumTexturePools];
    RwInt32 i = gNumTexturePools;
    do { pPool--; total += pPool->GetMemoryUsed(); i--; } while (i != 0);
}
return total;
```

Measured in a scratch file with cl 13.00.9466 at `/O2 /Gy /GX /MT`, a 28-byte struct array and a call in the loop:

| Form | Load into | Counter | Total |
|---|---|---|---|
| `int i = gNum; if (i) { p = &gPools[i]; do ... }` (one read) | `edi` | `edi` | `ebx` |
| `if (gNum) { int i = gNum; p = &gPools[i]; ...` | `edi` | `edi` | `ebx` |
| `if (gNum) { int i = gNum; p = &gPools[gNum]; ...` (pointer last) | `esi`, the pointer's | `ebx`, by an extra `mov` | `edi` |
| `int i = gNum; if (gNum) { p = &gPools[gNum]; ...` | `esi` | `ebx`, by an extra `mov` | `edi` |
| `if (gNum) { p = &gPools[gNum]; int i = gNum; ...` (counter last) | `ebx` | `ebx` | `edi`: the original |
| `p = &gPools[gNum]; int i = gNum; if (i) ...` at the top | `edi` | `edi` | `ebx` |
| `for` and `while` loops over `gNum` | `eax`, then copied | `ebx` | `edi` |

Only the counter-last form inside the `if` has the original's code. Which register the total gets follows from where the load goes, but not
by a rule simple enough to state from these: with one read into the counter the counter takes `edi`, and with the read
shared it takes `ebx`.

**Try:** where a loop's counter and another local have each other's registers and the count comes from a global, look at
which local the global's load goes to. Initialising the counter from the global last puts the load in its register.
Reading the global several times instead of once is a FAKEMATCH unless it's how the code reads anyway (#2035).
