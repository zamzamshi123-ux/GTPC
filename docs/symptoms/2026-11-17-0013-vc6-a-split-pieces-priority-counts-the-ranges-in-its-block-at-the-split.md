# VC6: a split piece's priority counts the ranges in its block at the time of the split

Family: locals

**Symptom:** a RenderWare function (VC6) matches its SDK object with registers masked, but in one short block two
values take each other's registers: in 761170's point-count bitfield store (`mov ecx, [esp+desc]; mov al, [count];
shl al, 4; mov dl, [ecx]; ...`) the object has desc in eax and the count in cl. Casts, `& 0xf`, copies, the store's
place and declaration orders don't move it. Seen in `_rxD3D9VertexShaderDefaultLightingCallBack` (761170).

**Why:** both are coloured ranges (the logging C2's `node` lines; no round-robin pick), so the one coloured first takes
eax. The shifted count is a temp whose priority comes from the first count: refs 8 times the 4 ranges its block
references, 32. desc is dropped early in the first pass (a loop counter takes its last callee-saved register) and split;
the reload piece in this block gets its priority when the pieces are made: refs 4 times the ranges the block references
*then*, which include the pieces of every range dropped and split by that point (constant pieces show as `uses ...
refs=0`). With 7 ranges it is 28 and loses; equal priorities go to the higher `order`, the temp's. So a change anywhere
that changes which ranges are dropped and split before desc (and where their pieces start) moves this store: with
locals for the output calls' vectors (`pos = RwMatrixGetPos(RwFrameGetLTM(...))`) in place of an `ltm` local, the
block has 9 ranges at the split (two more constant pieces), desc's piece is 36 and takes eax, and the count gets cl.
An extra reference to desc in the block (a volatile store) gives the same registers, which is how to confirm it.

**Try:** compare the logging C2's priority of the two `node` lines; if the one that loses is a split piece, look at its
block in the dump just before its `node` line (the ranges counted are its `uses` lines plus older ranges not printed).
Forms that change other ranges' drops (locals holding call results, which piece of a pointer chain is a variable) move
the count; front-end-only spellings don't. Kit: ~/.cache/gtasa-pc/helpers/r761b/ (pr.py, blk.py).
