# VC6: a named copy of a value changed in place moves colour priorities, the x87 home is a stack-slot decision, and locals have scheduler node costs

Family: locals

**Symptom:** a VC6 function is tagged for something other than operand rank. It may use labels or copied tests to
shift register colouring, a volatile that picks which value stays on the x87 stack, or bracket pads that pay the
scheduler's node count. Renumbering locals
([11-26-1001's numbering file](2026-11-26-1001-vc6-numbers-locals-by-first-use-ranks-an-early-offset-read-by-its-symbols-index-and-renumbers-unevenly-across-block-scoped-declarations.md))
doesn't touch any of them.

**Try:** use the lever that matches the mechanism.

- **Colouring: a named copy of a value modified in place** (v6d, #4183). VC6 colours ranges by priority. Per block,
  w = loop factor × n, where n is the class's ranges referenced in the block. A range gains w × refs where it is
  referenced and loses w where it is only live through. RwD3D9RasterStreamReadDDS's (81f360) skip path halved
  levelHeight in place, and only a label-copied height clamp gave the exe's registers. The plain clamps were 186
  lines off. A copy `h = levelHeight;` beside the existing `w` (d3d9dxttex.c:1287, then `h >>= 2;` at :1298) moves
  the compressed path's height references into a new range, and the code bytes come out identical to the label
  form's (0 lines off). The priorities were levelWidth 516 (eax), levelHeight 476 (edx), h 232 and raster 202, where
  plain gave 492, 460 and 194. All four copy placements matched, and the label-free form matched only with `h`. The
  DXT1 scan's labels stay (FAKEMATCH #3039 at :1379). There raster needs +33 against the size webs, and about 15
  natural forms didn't give it.
- **The x87 home is a stack-slot decision, not a rank** (v6n, #3024). In toys with one if, VC6 carries one x87 slot
  into the arm. The last-defined operand the arm consumes takes it. Earlier-defined operands are stored and read
  back as memory operands, and a value live past the join stays as well. For the then-arm `y*z` with the test on x,
  VC6 stores x and y and keeps z. This refines vcf's "the member defined first is homed" to "all but the last
  defined". In `_rpD3D9VertexDeclarationInstTangent` (754e20), cp.x's common subexpression is carried into the y and
  z blocks, and that keeps every copy of it. So no named value defined after the SDK's cross-product macro gets the
  exe's home. Field symbols are numbered by first use, but flipping cp.x and cp.y's numbers gave identical code.
  The best new form was `const RwReal det = cp.x;` in the x block's then-arm, 25 lines off against plain's 29. The
  tag stays.
- **Scheduler node costs of locals** (v6n, #2291, CameraSync 7ee5a0 and CameraBuildParallelViewMatrix 7ef1f0). VC6's
  count needs 199 nodes, and only nodes ahead of the second cut count
  ([11-25-1543](2026-11-25-1543-single-bracket-pairs-that-pay-a-scheduler-count-are-plain-code-and-only-nodes-ahead-of-the-cut-in-stream-order-count.md)).
  Pointer locals to members (`const RwV3d *at = &cameraLTM->at` and three more, all 15 subsets) remove 1 to 5 nodes
  each (187 to 198) and disturb colouring. A float local for a member read costs 0 nodes if it is assigned at its use,
  where it is copy-propagated, and hoists the load if it is assigned at the top. A named local for a macro's result,
  `dot = RwV3dDotProduct(&vVector, &cameraLTM->pos);` and then `0.5f - (scale + dot)`, is +1 node per use, the same
  as a whole-RHS bracket pair but readable. Only two such dots sit ahead of the cut, so readable forms peak at 190
  nodes: 37 bytes off from +120 (perspective) and 33 from +6c (parallel). The tag stays.

Kits: `~/.cache/gtasa-pc/fm/v6d/h` (skip.py, dxt.py, keys.py: priority to register per named range),
`fm/v6n/m` (x87 toys t1.c, t3.c), `fm/v6n/cam/gen.py` (both view builders from knobs).
