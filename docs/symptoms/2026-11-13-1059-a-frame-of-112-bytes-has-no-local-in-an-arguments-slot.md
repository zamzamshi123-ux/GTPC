# A frame of 112 bytes has no local in an argument's slot

Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.

Family: locals

**Symptom:** a local the original keeps in an argument's place (an `esp` offset above the return address) has a slot
of its own in ours, or the other way round, and the rest of the frame is shifted by that slot. Or a whole frame's
locals move out of the arguments' slots after a change that only added a variable or made one bigger.

**Try:** read the function's `frame args` line (docs/decompiling.md#the-stack-frame). When a variable took an argument's
slot (`taken` above 0) and the new slots come to 112 bytes or more, cl 13 throws the packing away and packs every local
again with no argument slots (a `frame again` line, then the second packing's `frame var` lines). So for a local to be
in an argument's place, the new slots, with that local out of them, must come to less than 112 bytes; and a local in
its own slot in a big frame may be one that took an argument's slot first. `CWorld::TestSphereAgainstSectorList`
(566140): `Distance` takes `list`'s slot, the new slots come to 200 bytes, and it's packed again with `Distance` in a
slot of its own; 50 of 683 functions in 17 files' logs are packed again. Also: an argument the packing makes live with
every other (`live:` lists every id) takes no local, and a function with a 16-byte aligned local (`offered=0`)
offers none of its arguments' slots. `tools/frame-model.py whatif` packs again where cl does.
