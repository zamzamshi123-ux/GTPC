# A dword compare loop with a counter is an inlined helper, not memcmp

Folded into docs/decompiling.md#vc6s-inliner on 2026-11-15.

Family: calls

**Symptom:** a RenderWare draft compares two blocks with `memcmp(a, b, size) == 0`, and VC6 gives `repe cmpsd` (or
`repe cmpsb` for a size it doesn't know), where the original has a loop of its own: a counter set to the size in dwords
(`mov edx, 0x10`, or `lea ecx, [n*8]` / `shr ecx, 2` / `je` for a size worked out at run time), one pointer walked with
`add eax, 4`, the other reached through their difference (`mov esi, [ecx + eax]` / `cmp esi, [eax]`) and `dec` / `jne`.
Seen in d3d9device.c's `RwD3D9SetTransform` (7fa390), `RwD3D9SetTransformWorld` (7fa520) and
`RwD3D9CreateVertexDeclaration` (7faa30).

**Try:** a static helper that compares `size / sizeof(RwUInt32)` dwords and returns FALSE from inside the loop, TRUE
after it, called where the `memcmp` was. VC6 inlines it into every caller, so the SDK's object has no symbol for it (a
placeholder name is fine). All three matched with one helper:

```c
static RwBool
D3D9MemoryEqual(const void *a, const void *b, RwUInt32 size)
{
    const RwUInt32 *current = (const RwUInt32 *)b;
    const RwUInt32 *last = (const RwUInt32 *)a;
    RwUInt32 n = size / sizeof(RwUInt32);

    while (n)
    {
        if (*last != *current)
        {
            return FALSE;
        }
        last++;
        current++;
        n--;
    }

    return TRUE;
}
```

The pointer declared first (`current`, the second argument) is the one VC6 walks; with `last` declared first it walks
`last` and reaches `current` through the difference, the other way round from the original. The same loop written in the
caller with a `break` and a test after it keeps the test (`cmp eax, 0x10`); with a `goto` past a `return TRUE` it gives
the original's code, which is what the inlined helper's early return amounts to.
