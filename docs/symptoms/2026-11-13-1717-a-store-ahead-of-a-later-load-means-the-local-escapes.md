# A vector copy's store issued ahead of the next load: the local's address escapes

Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.

Family: locals

**Symptom:** a CVector copied member by member (`mov edx, [eax]; mov [esp+n], edx; mov edx, [eax+4]; ...`) where the
original stores each member before it loads the next one, and cl 13 hoists a later load above an earlier store (the
logging compiler's `sched node` lines have no edge from the store to that load, the original needs one). The x store
looks right only because it shares edx with the y load.

**Try:** make the copy's target a local whose address escapes. cl 13 adds a store-before-load edge between stores to
an escaping local and loads through a pointer loaded from memory, but not to loads through a parameter (the original's
`fld [esi]` still went first). In `FireOneInstantHitRound` (73af00) the hit ped's position and the bullet's path
were ONE variable, Android's otherwise unused `CVector Temp`, declared in the hit block (`Temp.FromSubtract(...);
Temp.Normalise();`: the call takes its address). That fixed this copy's order and, two blocks later, InflictDamage's
`push ecx` place, and the frame stayed 0x44 (at function scope it was 0x54). Probe with `gp = &v;` placed AFTER the
block: in front of the copy it adds a store that moves other loads. An unused `&v` or `(&v)->x` changes nothing.
