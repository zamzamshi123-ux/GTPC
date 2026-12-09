# Constant stores in another order than the original's can be a statement Android dropped

Folded into docs/decompiling.md#androids-unused-declarations on 2026-11-14.

Family: order

**Symptom:** a run of member stores comes out grouped by register (`mov [eax+20h], esi; mov [eax+2Ch], esi; mov [eax+1Ch],
edx; mov [eax+28h], edx`) where the original stores them in address order, vertex by vertex. In the scheduler log
they all have the same priority (3072 in `CCustomRoadsignMgr::CreateRoadsignAtomicA`, 6feda0), so they issue in block
order, and ours has the four `z = 0` stores first: the vertex copies' x and y are stored again after the scale
multiplies and cl keeps only the last stores, while the z copies are never touched again.

**Try:** look for a statement that would store the late members again in the original's order. Here the scale is a
`RwV3d` whose `z` nothing reads, and scaling z as well (`currVerts[k].z *= scale.z;` after each `y *= scale.y;`, a
product with 1.0f that cl folds) puts each vertex's z store after its y, as the original has it: 22 bytes to 16. A
member of a local struct that nothing reads is a hint that the original read it.
