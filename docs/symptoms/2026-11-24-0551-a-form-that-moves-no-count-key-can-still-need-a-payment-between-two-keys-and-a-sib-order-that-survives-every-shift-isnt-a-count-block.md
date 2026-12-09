# A form that moves no count key can still need a payment between two keys, and a SIB order that survives every shift isn't a count block

Family: tools

**Symptom:** a backed form in a count-fragile function costs no symbol (crY2's `valid.py --probe` shows no key
moving), yet the function differs once it's in. Or a form differs from PC only in a SIB operand order, which looks
like the order class of [count-fragile functions](../decompiling.md#count-fragile-functions).

**Try:** probe more than top-of-file shifts before calling it count-blocked, and before looking for a payment. cpy2
(#4043) measured two forms in `CCarCtrl::GenerateOneRandomCar` (430050):

- **Moving one key against another.** cro5's `float DirX = 1.0f; float DirY = 0.0f;` moves no key, but 430050 then
  differs by 1960 bytes from +0x68, where the registers of the `TotalCarsOnMap` sum change. The form keeps at
  top-of-file shifts -1 to -11, and also when only `CPopulation::m_LoadedBoats` (population.h:176) moves by -1 to -12.
  A -1 anywhere in carctrl.cpp, before the function or inside it, doesn't help. The constants change the function's
  own temporaries, and what fixes them is moving `m_LoadedBoats`' key relative to `TheCamera`'s (camera.h:1077), so a
  payment has to be one symbol fewer between those two declarations in carctrl's stream. The 38 casts there are all
  type-required or backed except TaskTimer.h:40's `(uint32)`, whose shape is undetermined. So no payment exists today,
  and the form stays a lead.
- **A SIB order that no shift fixes.** rvs's `bPoliceChaseCreated` flag form (an RV-noted site) also costs 0 keys and
  differs by 3 bytes at +0x445, `[eax+ecx]` against `[ecx+eax]`. No top-of-file shift from -32 to +32, no
  `m_LoadedBoats`-only shift from 1 to 63, no 1 to 3 unused locals and no 1 to 3 extra casts in the function changes
  it. Android's braced block (the DWARF has a lexical block there, with a const_value 0 flag) gives the same 3 bytes,
  and `== true` gives 403. That's not a count block, and the RV note stays as written.

So an unknown key-relative shift is the third thing to probe after top-of-file shifts and the unit's own stream
(cwprobe's `--own`): count the declarations between the two keys' includes, mod 64. cpy2's variants and logs are in
`~/.cache/gtasa-pc/fm/cpy2/v/`, and its table is `~/.cache/gtasa-pc/fm/cpy2-result.txt`. The six header-inline casts
it removed, which gave Camera its room back, are in
[the casts file](2026-11-23-2320-every-c-style-or-named-cast-costs-its-unit-one-symbol-wherever-its-parsed-a-functional-cast-costs-none-and-libgtasas-conversion-column-shows-whether-the-cast-was-written.md).
