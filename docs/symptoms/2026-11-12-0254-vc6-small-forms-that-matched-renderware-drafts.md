# Small source forms that matched RenderWare drafts under VC6

Folded into docs/decompiling.md#compiler on 2026-11-15.

Family: flow

**Symptom:** a VC6 RenderWare draft is close but one of these shows: `test reg, reg` / `jbe` in the original where VC6
gives `je`; a bounds test inside a loop (`(j < n) ? &a[j] : NULL`) that VC6 drops as the loop already tested it;
`[nodes + offset]` address operands the other way round after a structure copy; `mov al, 8` / `sub al, dl` where the
original has `mov eax, 8` / `sub eax, edx` before a shift; a value stored to its slot in both arms of a branch
(`mov [esp+10h], eax` twice); a null test of a call's result repeated in each branch where VC6 shares one.

**Try:** an unsigned count tested `> 0` gives `jbe` (`_ForAllNodesWriteClusterAllocations`, 80fc30, p2dep.c); in the
same function, the loop's `RxPipelineCluster *pipelineCluster = NULL;` declared before `RwReqEntry *reqEntry = (j <
...numused) ? ... : NULL;`, both initialised where declared, keeps the bounds test (26 instructions to 0 with the
`> 0` tests). `memcpy(&dstPipe->nodes[i], &srcPipe->nodes[i], sizeof(RxPipelineNode))` for the structure copy gives the
original's `[eax + ebx + 0xc]` in `LockPipelineExpandData` (8065e0). Android's `static OctantMap GetOctAdr(RwRGBA *c)`
with `int cs = 8 - QuantDepth;`, inlined by VC6, gives the 32-bit subtraction and the red-first loads in
`RwPalQuantAddImage` (80aa80, palquant.c). `if (cluster2add == NULL) destnumcli = n; else destnumcli = n + 1;` gives the
store in each arm in `_NodeClone` (805a20). `if (!world->rootSector) { RpWorldDestroy(world); return NULL; }` in each
branch of `RpWorldStreamRead` (762960) gives the original's two tests. The D3D pool chosen in an if/else into a
`D3DPOOL pool` local before the call, instead of a `?:` argument, matched `RwD3D9DynamicVertexBufferCreate` (7f5a00).
In `RwMatrixScale` (7f22c0) every post-concatenation product written `((m) * (s))`, as a macro would give it,
matched the operand loads (found by a coordinate search over bracket forms of each product).
