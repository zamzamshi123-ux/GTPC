# A local in no lexical block after an `if` means the `if` returned; two locals of one name are two variables

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: flow

**Symptom:** one path of a function matches but for where a pointer is kept (in a register where the original
reloads it from its slot, or the other way round), and the draft has one variable for two paths of an `if` and
`else`. `CAnimManager::LoadAnimFile` (4d47f0): one `pAnimBlock` at the top for the ANP2/ANP3 path and the old format,
an if and else with the tail shared, 1003 bytes differing; the old format kept the hierarchy's induction and
pAnimBlock in esi where the original keeps the first in memory and reloads the second.

**Try:** `tools/locals.py` in ../gtasa-android. 4d47f0 has two `pAnimBlock`s: one in the ANP2/ANP3 block's lexical
block (line 1040) and one at the function's own level (line 1263), in no lexical block at all, so the old format
isn't an `else { ... }` (which would have a block) but code after an `if` that returns. Android's text has exactly
that: the ANP2/ANP3 path with its own pAnimBlock, its own copy of `if (animIndex > ms_numAnimations) ...` and a
`return`, and the old format at the function's level with `CAnimBlock *pAnimBlock = GetAnimationBlock(...)`. With
it the old format matches but for relocations (615 bytes, all in the other path). The opposite case, a block round
the rest of a body, is 2026-11-14-0233's. The same pass found `CHud::DrawRadar`'s (58a330) loop index an `int32` in
the DWARF where the draft had a UInt16: as an Int32 it counts up in a register and is stored for the fild as the
original's is (1085 bytes to 1023).
