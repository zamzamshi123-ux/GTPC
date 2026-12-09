# Trailing stores written in both arms keep the first arm's copy

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: flow

**Symptom:** an if/else whose two arms end with the same stores, where the original falls from the first arm straight
into those stores, with the second arm laid out after them and jumping back up; ours, with the stores written once
after the if/else, has the first arm jump down to them and the second arm fall in, and cl also sinks a store the two
arms had in common just before (here the `alpha` bitfield) into the shared block. The registers of the whole function
can differ with it. `_rwD3D9NativeTextureRead` (4cd820, game flags): the compressed branch's cube and non-cube arms
both end with `rasExt->compressed = TRUE; rasExt->d3dFormat = d3dFormat;`, 1280 bytes off with them after the arms.

**Try:** write the stores at the end of each arm. cl cross-jumps the two copies and keeps the first arm's, so the
second arm jumps into it, and the arms' own earlier stores stay where they are: 1280 -> 43 bytes, then 0 with
`rasExt` taken before the level count. This is the source form, not a workaround: cl adds no copy the source lacks.
