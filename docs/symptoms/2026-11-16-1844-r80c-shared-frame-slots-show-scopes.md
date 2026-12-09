# An SDK object's shared frame slots show its variables' scopes

Family: locals

**Symptom:** the original's frame puts two address-taken locals (out-pointers passed to a lock call) at one esp slot in
some paths and at another slot in others, where ours keeps one variable at one slot everywhere. VC6 (9044) packs frame
slots by liveness, but an address-taken local counts as live through its whole scope: a function-level `void
*lockedVertices` blocked the block-level `lockedIndices` from its slot, so `lockedIndices` took a dead register
variable's slot (useTexCoords') instead. Declaration order changes no slot.

**Try:** read the slot sharing as scope evidence. In `rxD3D9SubmitNode` (80e270) the SDK object shares one slot between
the indexed path's two vertex-buffer locks and its index-buffer lock, and gives the unindexed path's lock another slot
(primType's, dead there); one variable declared in the indexed block and reused for the index lock, plus one declared in
the unindexed block, gives the same sharing. Three per-path variables don't (each lock gets its own slot). The same
read also showed that rwcore.lib's object for this function is byte-identical to the exe apart from relocations and
jump-table bytes, so the SDK object is the target itself, not a near guide.
