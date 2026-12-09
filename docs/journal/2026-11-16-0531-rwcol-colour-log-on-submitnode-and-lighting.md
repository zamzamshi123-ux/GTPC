# 2026-11-16: rwcol, VC6 colour and spill logs on rxD3D9SubmitNode and the vertex shader lighting callback

**Done:** `rxD3D9SubmitNode` (80e270, 226 / 448) and `_rxD3D9VertexShaderDefaultLightingCallBack` (761170, 197 / 85),
the two RW drafts asm18 doesn't hold. I ran both through the logging VC6 with vc6spill's `sphook` installed (restored
afterwards) and compared them with the SDK objects. I used rw17's harness and made 30 variants and probes. Neither
matches. Each draft gets a `(rwcol)` note with the pass-by-pass picture and the requirement. The code is unchanged.

**Learned:**
- VC6's first colouring pass is one list sorted by prio. A variable that the original holds in different registers per
  arm, or in a register over only one region, was dropped in that pass and coloured as pieces later. Symptom
  2026-11-16-0531-vc6-per-arm-registers-mean-a-first-pass-drop.
- 761170: curLight (prio -28) takes ebx, the last register, and drops lighting (prio -58). One read of lighting in
  the inner light loop (a probe) puts lighting first: the atomic arm's sector loop then matches (197 -> 148 off). The
  sector arm and the entry zero still need lighting split per arm, so curLight must also be dropped in the first
  pass. The only neighbours that could take ebx first are three constant pieces of weight -1.
- 80e270: primCount is two webs. The unindexed one gets esi as in the SDK object. The indexed one is dropped in the
  first pass, when indices takes ebp, as the SDK's must be (colouring it whole puts it in ebp). Its second-pass piece
  then finds no free register, because vertexSize's and numVertices' pieces hold what the SDK object leaves free.

**Next:** 80e270 needs the second pass's piece boundaries, which come from the split dataflow. A hook that logs each
piece's blocks (vc6split_MakePieces 107448ef) would show which piece of vertexSize or numVertices covers primCount's.
761170 needs the three constant pieces at prio 0, 0 and -5 named: which constant each is and where it is used.

Kit: the rw17 harness, copied to ~/.cache/gtasa-pc/helpers/rwcol/colourlog/ (rv.py now takes PRE/PREAT for probe declarations; cl.py splits
a function's colour log and names the sphook lines; nm.py names drop lines by range id).
