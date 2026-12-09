# cl 13's scheduler memory edges follow the stored type

Family: order

**Symptom:** in a block that copies vectors to the frame and then stores them through a pointer, the original keeps
each vertex's int colour store in its statement place, where ours sinks every colour store to the region's end.
`sub_710d50`'s quad loop (StencilShadows.cpp, 710d50) logs it: each float position store through `eax` has a `succ`
edge to every later float load of the frame copies v2-v5 (`mov [eax+72], ecx` -> the loads of `_v4$` and `_v5$`), while
the int colour stores (`mov [eax+60], esi`, prio 9216) have edges only to the int counter temporary `tv152`. The frame
copies aren't address-taken, so the edges come from the access types, not from the addresses.

**Try:** when a store issues later than the original's, look at its `sched node` line's `succ` list: a store whose type
matches no later load has no successor and sinks. The original's order then needs later accesses of the same type (or a
store of another type). For 710d50 none of `CVector v[6]`, a walking `pVertices++`, the colour through
`&TempVertexBuffer.m_3d[first + k]`, `pVertices[k].objVertex = vk;` struct copies or an `if (0)` address escape of the
copies gave it (326 to 817 bytes); it's still open.
