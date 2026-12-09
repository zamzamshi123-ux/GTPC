# 2026-11-19: fm8, the skin plugin's D3D9 instance tags its own code settles (#2971, part of #2854)

**Done:** the second part of fm8's pass over the RenderWare FAKEMATCH issues. Only comments change, so the exes don't.

- **#2971** (`_rpD3D9SkinAtomicCreateVertexBuffer` 7c9680, its last tag). The CPU-skinned normals pick their stream with
  `stream = 0;` and then work through `vertexStream[stream]`. That is how every other declaration block of the function
  is written:
  - the shader branch's normals have the same statements, under `stream = (usageFlags &
    rpD3D9GEOMETRYUSAGE_DYNAMICNORMALS) ? 0 : numStreams - 1;`;
  - its bones use a fixed `stream = numStreams - 1;`;
  - this branch's prelight and texture coordinates pick their stream the same way.

  CPU-skinned normals always go in the dynamic stream, so the pick is a constant 0. That pattern is the function's
  own, matched under VC6, and nothing has to be invented for it. Through `[0]` or `->`, VC6 folds the positions'
  stored 12 into the stride (59 masked off; #2941, #2964). libGTASA has no D3D9 skin driver, so no DWARF bears on it.
- **#2854, part 1** (`_rpD3D9SkinGeometryReinstance` 7c90d0). The remap pointer's local is assigned after the clamp
  because the SDK object reads `skin->skinSplitData.matrixRemapIndices` again after the store. Of the two orders of
  that assignment and `numNodes = hierarchy->numNodes;`, only this one gives the object's code (numNodes first is 18
  lines off). So it's the one order of two plain statements that the bytes allow, as in fm1's #2129 and fm6's #2805.
  Parts 2 and 3 stay tagged:
  - the prelight loop's colour local, which has no DWARF and isn't the SDK atomic callback's shape (batch6);
  - the five setup assignments, where 5 of 120 orders match, so the bytes don't pick one.

**Not changed:** #1973 (`firstHeader`) has no backed form. The driver's `_rxD3D9Instance` unlocks through
`resEntryHeader->indexBuffer`, but it doesn't reassign the header, so it doesn't apply.
