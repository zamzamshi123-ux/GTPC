# 2026-11-16: rw7, D3D9WorldSectorDefaultInstanceCallback matches; PlaneSectorStreamRead's rotation read

**Done.** `D3D9WorldSectorDefaultInstanceCallback` (75e5e0) matches rpworld.lib's nodeD3D9WorldSectorAllInOne.obj
(the exe's bytes). Its five vertex-declaration calls each read their source pointer into a local ahead of the call, as
the pre-light block already did with `color`. One invented part is tagged FAKEMATCH (#2852): the positions' local has
a `{ }` block of its own. A function-scope `pos` assigned again before the tangents' call gives the same bytes, so the
bytes don't fix its scope.

**How:** an index in place of the tangents' `?:` swapped the ebx/ebp pairs to the SDK object's (79 -> 62 lines). The
colour log showed why: the `?:` blocks cost the instance offset 6 points of priority, and it then lost to the
pre-light loop's instance pointer. The SDK object loads `sector->vertices` ahead of the `?:` test, which a local gives.
That local alone shuffled the colouring from the top. A greedy volatile search (helpers/w16b/gv.py, copied into
build/rw7) then dropped 118 -> 64 at any `has*` flag read. The tail and pairs were right by then, and the arguments'
scratch registers were one turn off. Reading the positions' pointer into a local too took it to 54 (9 masked).
Doing the same for every call gave 0.

**Not matched:** PlaneSectorStreamRead (763310), still 71. vc6rot's rothook shows each arm needs one more round-robin
turn between `lea &version` and the flags load. The SDK's lone bad-version block has `lea ecx`, so the per-arm order
looks like lea, error block, flags, with one RWERROR per arm cross-jumped into one block. VC6 walks the read ahead of
the error block for every `||`/`&&` form tried, so the copies' registers differ and they merge pairwise (77). Two
separate ifs do walk their errors inline (95). Android's RwMem* statements change nothing. Note in babinwor.c.

**Next:** for 763310, a one-test form of the version check whose error block VC6 keeps inline. For 759790, try the
same pointer-local reading: its `?:` is still hoisted.
