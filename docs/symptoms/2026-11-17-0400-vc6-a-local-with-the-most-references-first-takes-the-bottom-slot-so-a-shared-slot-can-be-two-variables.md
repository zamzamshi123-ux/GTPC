# VC6: a local reaching the top reference count first takes the bottom slot, so a shared slot can be two variables

Family: locals

**Symptom:** a VC6 (RenderWare) draft whose code is the SDK object's but for esp offsets, and the slots are a
rotation: one local sits at the bottom of the frame (`[esp+10h]`) where the SDK object has it above four others,
and those four are each 4 bytes lower. The local is address-taken (a lock's out-pointer, `&lockedVertices`) and is
shared by several paths. In `rxD3D9SubmitNode` (80e270) one block-level lockedVertices served the small path's lock,
the large path's lock and its index-buffer lock: 0x10 here, 0x20 in the SDK object.

**Cause:** under 128 bytes of locals VC6 doesn't sort the frame, but its list is still ordered: 4-byte locals by
reference count, and a variable moves up only past same-size ones with STRICTLY fewer references, so among ties the
one that reached the count first (in the walk, block by block) stays ahead
(docs/journal/2026-11-15-1124-vc6frame-*). The hooked frame log (`ida/vc6frame2/kit/hk6.py`, `vframe var` lines)
gave the shared lockedVertices 9 references, tied with primCount, numVertices and vertices, and it reached 9 first,
so it took the first slot. The SDK object's order (primCount, numVertices, vertices, vertexSize with 7, then the
lock) needs 7 or fewer.

**Try:** count the slot's references in the SDK object and split the variable along its paths: one lockedVertices
in the small path's block and one in the large path's block (reused for the index lock) have 3 and 6 references,
fall below vertexSize in the list, and as sibling scopes share one slot (the packer takes the newest slot they don't
conflict with), which is the SDK's [esp+20h] (80e270: 73 -> 31 raw, frame exact). Declaration order, function scope
or a narrower block for the single variable changed nothing: only the count does.
