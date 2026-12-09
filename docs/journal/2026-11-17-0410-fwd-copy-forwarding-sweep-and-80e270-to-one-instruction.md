# 2026-11-17: copy forwarding sweep over four RW drafts; rxD3D9SubmitNode to one instruction (fwd)

**Question:** #2993 found that VC6 forwards plain copies but not an identical-arms `?:`'s merged value. Do the
drafts whose gap is register colouring have copies the SDK keeps in their own registers? Targets: 80e270, 754e20,
759790, 81f360. Results in `~/.cache/gtasa-pc/nearmiss/fwd.txt`.

**Done:** `rxD3D9SubmitNode` (80e270) from 223 to 1 instruction off its SDK object (= the exe; 2 bytes in try-func):
- `RwUInt32 i = useTexCoords ? numVertices : numVertices;` in the large path (invented): 223 -> 73. The copy is
  followed by `if (useTexCoords)`, so the `?:` costs no compare (the limit r75f found on 75f0b0: a kept `?:` needs a
  test of the same value right after). `src = vertices` (forwarded into the loops' temporaries) gives nothing with
  any condition but vertices, which keeps a real test.
- One lockedVertices per path: 73 -> 31, frame exact (the frame list orders 4-byte locals by references; symptom
  2026-11-17-0400).
- The indexed fallback inside `if (FAILED(hr))`: 31 -> 1 (no epilogue copy).
- Left: `test ebp, ebp` for `indices != NULL` where the SDK has `cmp ebp, ebx`. sphook: the zero's entry piece ends
  at the numVertices test's block, and the indices test's zero use is in no piece (an immediate). ~60 no-code
  variants (spellings, constant-first flips, declaration permutations, identical-arms copies) left it at 1.

**No lever:** 754e20 (80 masked; best 76 with a `&texCoord[a].v` pointer), 759790 (176 / 38; cacheOffset already has
its own range, the other `?:` forms fold), 81f360 (44 masked vs the exe; no local-to-local copies round raster,
convert and isCubeMap). Each draft has a (fwd) note.

Kit: `~/.cache/gtasa-pc/helpers/fwd/` (`gv.py` a generic cut-copy scorer for 754/759/81f; `80_*.sh/py` r80c's 80e270
kit retargeted).
