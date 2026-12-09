# 2026-11-07: d3d9's world pipeline objects

**Done:** part 4 of #341 (branch `chunk-341-d3d9-part4-zsrv`, on top of #956, #971 and #996): five rpworld.lib objects
whose bytes are the game's, each in its own file under `src/RenderWare/driver/d3d9/`. `D3D9lights.c` 10 of 12,
`d3d9usage.c` 9 of 10, `D3D9pipe.c` 11 of 15, `nodeD3D9AtomicAllInOne.c` 5 of 8, `nodeD3D9WorldSectorAllInOne.c` 3 of 6:
38 match, 9 are drafts each saying what differs, and four big ones are still in asm (`D3D9AtomicDefaultInstanceCallback`,
`_rxD3D9VertexShaderAtomicAllInOneNode`, `D3D9WorldSectorDefaultInstanceCallback`, `_rxD3D9VertexShaderWorldSectorAllInOneNode`).

**Learned:** mapping the rest of #341 by masked bytes ([symptoms](../decompiling.md#what-the-code-does-game))
showed most of it is SDK code from rpworld, rpskin, rpmatfx and rwcore objects. Two new symptoms: the 9044 compiler's
zero extension inside a loop and its `je` for a for loop's first test. The drafts are register allocation, a `push` placed
before a test, merged `return FALSE` tails and the 9044 compiler keeping locals in dead argument slots.

**Decided:** every file static of `D3D9lights.c` is `extern` (#967's family). Drafts that a matching function or a node
definition refers to stay compiled outside `NONMATCHING`. `D3D9VertexElementSortCB` is external until its only user, the
atomic instance callback, is written (#1032).

**Next:** the four functions still in asm, then the rest of #341: `d3d9vertexdeclaration`, `d3d9vertexshader(utils)`,
`wrldpipe`, the skin and matfx D3D9 objects and `d3d9dxttex`, all with the SDK's bytes.
