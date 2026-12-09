# 2026-11-15: a VC6 frame log hook, and the frames of four RW drafts (vc6frame2)

**Done:** a frame log hook for VC6's C2.DLL (9044), `ida/vc6frame2/kit/hk6.py apply|restore`, patched into the
worktree's logging copy only (in the free tail of patch-c2.py's `.c2log` section) and restored after. It adds to the
/d2Fg log, per function: `vframe walk` (every reference the list insert at 10713312 counts, in walk order),
`vframe list` (each variable's list place, name, kind, size, references, alignment and its live-with-all bit, after
10713312's list is numbered), `vframe conf` (each variable's conflict set, before packing) and `vframe slots` (each slot's
size, references and members, after 1074764f packs and sorts them). `fsim.py` replays VC6's list, packing (argument
slots, newest slot first, the 112-byte repack) and the over-128 quicksort from that log, and reproduces all 49 frames
of d3d9vertexdeclaration.c, nodeD3D9AtomicAllInOne.c, skind3d9instance.c and effectPipesD3D9.c, and three tiny cases
whose listings agree. `smap2.py` names the SDK object's slots by aligning it with our listing; `fit6.py` and
`greedy6.py` search reference changes for the SDK's slots.

**Learned:**
- VC6 counts only memory operands, after register allocation (the hooked counts equal the listing's memory operands,
  within one), so a frame order that needs many references more or fewer follows a colouring difference.
- 7578c0: the slots' members are the SDK's; the order needs numStreams 19 -> 9, usageFlags 11 -> 8, numTexCoords
  5 -> 6, which is the original's numStreams in ebx.
- 7c9680: needs numStreams 5 -> 7/8 and n 3 -> 0, which is the original's numStreams in memory and its pointer-walked
  destroy loop.
- 754e20: the extra slot is a spill of RwMalloc's result.
- 8149e0: its registers agree, but 9 of 33 SDK slots have other members, and no reference change of one or two
  variables gets them; a greedy search needs five asymmetric ones, and declaring the triangle blocks' variables once
  isn't it either.

**Decided:** notes only, no code changes. Without the colouring, no source form for the first three is backed, and
the 8149e0 search found no natural form.

**Next:** 7578c0 and 7c9680 wait on numStreams' colouring. For 8149e0, the conflict sets (`vframe conf`) of the SDK's
pairing would have to differ, so look at liveness: which of its variables are live together in the original (for
example, whether the triangle blocks really are two copies of one block).
