# A dead read after `x *= 2` keeps the doubled value in x's own register: `add r, r` where cl writes `lea r2, [r + r]`

Family: locals

**Symptom:** the original doubles a coloured local in place and passes it on, `add edi, edi; push edi`, where ours
writes `lea edx, [edi + edi]; push edx`, and the scratch registers after it are one round-robin turn off (the `lea`
took a pick). Passing `x * 2`, `x << 1`, `x + x`, `2 * x`, a cast, a named `int`/`UInt32` local for the product, or
`x *= 2` (or `x += x`) before the call all give the `lea`.

**Why:** with nothing reading `x` after the call, `x *= 2`'s store is dead, so the product is a scratch temporary that
goes straight to the push. The scratch picker ([decompiling.md](../decompiling.md#scratch-registers)) can't give it
`edi`, which still belongs to `x`'s coloured range, so it takes the next round-robin register. In the original the
doubled value was `x`'s own def, coloured with it.

**Try:** `x *= 2;` before the call and a dead read of `x` after it under a local constant flag
(`bool bDebug = false; if (bDebug) p[0] = x;`). The flag is folded only after dead-store elimination, so the store
survives that pass as a def of `x`, the two-address `add` goes in `x`'s register, and the dead read then leaves no
code. In `CAEBankLoader::UpdateVirtualChannels` (4e0450) this took the draft from 9 masked instructions (with asm8's
top dead block for the address sum, 2026-11-16-0007) to byte for byte the original's (FAKEMATCH #2740). The read is
invented; a natural form would be a later use of `x` that leaves no instructions.
