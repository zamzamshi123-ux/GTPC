# VC6 numbers locals by first use, ranks an early offset read by its symbol's index, and renumbers unevenly across block-scoped declarations

Family: locals

**Symptom:** a VC6 (RenderWare) function whose sum terms or product operands load in the wrong order, with a `volatile`
read or an odd bracket in ours to steer them. Moving declarations around or respelling a term changes nothing.
#2668 (`_rpD3D9VertexDeclarationInstWeights`, 752320) and #2799 (`Blend2Weights`, 7ca410) were both such tags.
Both are now closed: #4172 with `RwUInt8 *dst = mem;` per case, and #4178 with
`const RwV3d *inNormal = originalNormals;`.

**Try:** know what moves VC6's numbers. Read each variant's ranks from the logging compiler's commute log, with
nothing held fixed.

- **Locals are numbered by first use, not by declaration** (b2s; extends
  [11-13-2023](2026-11-13-2023-vc6-numbers-locals-by-first-use.md)). In Blend2Weights the parameters are numbered in
  reverse: stride 1, originalNormals 2, normals 3, up to numVertices 9. The locals follow by first occurrence: i 10,
  matrixIndices 11, matrix0 12, matrix1 13. All 24 function-top declaration orders, 6 loop-top ones and the
  uninitialised forms gave the same indices and bytes. Only a new enregistered symbol, or code that moves a first
  use, changes an index. A loop-level local declared after matrix1 gets 14 (skind3d9generic.c:263). Struct members
  are numbered by first use too (v6n), but see the x87 file below.
- **The early pass ranks an offset read by index** (b2s). A read `[(add sym #off)]` ranks `102.(0x20 * index +
  2 * offset + 0x27)`. That is monotonic in the index, with no mod 8, so a local with a higher index outranks
  `matrix0` at equal offsets. A bare read at offset 0 is `1.((index mod 8) << 13 | 7)`. In the late pass a temporary
  `[tvN]` is `1.((N mod 4) << 14 | 7)`. On an exact late tie the early pass's order stands, and the early winner is
  the one loaded. b2w's "a tie loads the matrix" held only because originalNormals is index 2. Read through
  `inNormal` (index 14), the tie loads the normal. Two ties in one statement group that need opposite winners can't
  both be met by one local.
- **Address temporaries are per base symbol.** A new local for the normals renumbered only the normal temporaries
  (638/643 to 681/686 with one block local) and left matrix0's (563/571) alone. A local for originalVertices renumbered
  only the vertex temporaries.
- **VC6 numbers address temporaries after the whole function parses** (v6m). An extra live statement in any case,
  even a later one, moves every number: `dst[9] = 7;` after UBYTE4N added 3 to D3DCOLOR's and UBYTE4N's base
  temporaries. Folded spellings (`[0]` against `*`, `++i`, integer casts, an unused local) move nothing. Dead-store
  splits move all four of InstWeights' temporaries together by 2.
- **Block-scoped declarations move them unevenly** (v6m). One case's `{ RwUInt8 *dst = mem; ... }` shifts the
  classes by case-dependent amounts. With all 15 cases blocked (d3d9vertexdeclaration.c:122 onwards), the
  temporaries are (1073, 1132 | 1551, 1673), giving the SDK's classes and 0 lines off. With a function-level `dst`
  it is 13 lines off. When no folded or dead-store text moves one region's temporaries against another's, try one
  walking pointer per block.
- **The blocks renumber forwarded `_res` symbols too** (aud73). UBYTE4N's forwarded `_res` went from 2.3f7b with one
  function-level dst to 2.413b with the blocks. #4172's comment had computed dst+1's class with `_res` held fixed and
  called it 0. The log gives dst+1's `[tv1673]` 2.4022, so class 1, under `_res` at 2.413b (dst+2's `[tv1551]` is
  2.c022, class 3). #4173 corrected the comment and
  decompiling.md's volatile line. A rank target computed with one symbol held fixed can name the wrong class even
  when the bytes match.
- **Integer sums** (v6m). `0xff - a - b - c` is one n-ary add sorted by rank, highest first. Integer brackets and
  casts leave no node (all 36 groupings and 9 cast types were identical). A byte re-read through an address
  temporary ranks `2.((tvN mod 4) << 14 | 0x22)`, a forwarded scalar `2.(N << 5 | 0x1b)`, and a volatile read
  `1.001b`, the lowest. Terms sorted after a forwarded register value are loaded into a register. Terms before it
  fold into `sub reg,[m]`. A store through any pointer type, or to a global, makes the bytes re-read. A store to
  the same base at another offset, or to a local, doesn't.

Limits: block scope and first-use numbering can't separate tails VC6's cross-jumper merges (#2864: block-scoped result
locals were 28 lines off, the same as plain, v6d). They don't decide an x87 home (#3024: 12 scope forms, all 29) or a
scheduler count (#2291). See
[11-26-1001's colouring file](2026-11-26-1001-vc6-a-named-copy-of-a-value-changed-in-place-moves-colour-priorities-the-x87-home-is-a-stack-slot-decision-and-locals-have-scheduler-node-costs.md).
Kits: `~/.cache/gtasa-pc/fm/v6m/k` (tv.py batch ranks), `fm/b2s/k` (gen.py, beamc.py: hold a solved site as a
constraint when a beam keeps renumbering it).
