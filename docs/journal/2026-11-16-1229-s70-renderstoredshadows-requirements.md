# 2026-11-16: RenderStoredShadows' two requirements made exact (s70)

**Done**: `CShadows::RenderStoredShadows` (70a960) is still a draft (750 bytes, 40 masked). Both things it needs were
found and checked against try-func with probe forms. Neither has a form the evidence allows, so only the draft's
comment changes.

**Learned**:
- First requirement: U must have no `#615` between its `fadd 1.0` and its `fmul 0.5`, in all four corners. A by-value
  inline probe, `static inline float H(float v) { return v * 0.5f; }` with `U = H(DotProduct(...) * (1.0f / SideSqr) +
  1.0f)`, takes the draft from 750 bytes / 40 masked to 17 / 2. All that's left is corner 0's V term order. Any three
  corners leave 4 to 27 masked.
- These forms keep the node or come out worse:
  - every one of 288 bracket shapes of U and 408 of V (asm18's 12 product shapes, both sum orders, double brackets);
  - splitting U (`U = ... + 1.0f; U *= 0.5f;`);
  - `/ 2.0f`;
  - `DU / SideSqr`, which gives the same code as `DU * (1.0f / SideSqr)`.

  A named one-use float leaves a node of its own, as the table in decompiling.md says.
- Second requirement: two or more fewer locals-class symbols ahead of corner 0 (x70). With the probe in place, either
  of these is an exact match (try-func `matches`):
  - MaxDeltaX and MaxDeltaY at function scope;
  - dropping Android's unused `CColPoint TestColPoint;`.

  The DWARF contradicts both: it puts MaxDeltaX/Y in the RenderShadowNum block (lines 1659 and 1660) and TestColPoint
  at function scope (line 1573). Sharing only MaxDeltaX isn't enough.
- None of these count as symbols:
  - the U/V locals, which are folded into the setters;
  - the inline getters' `this` (the sector getter written as a member read changes nothing);
  - a CVector2D for the water pass's MaxDelta.

  Declaring X at MinX's place renumbers the main pass (117 masked).
- Corner 0's V difference written by components, `CVector((float)X - Coors.x, (float)Y - Coors.y, -Coors.z)`, fixes
  the term order but subtracts x before loading the y float: 1 masked, 10 bytes. None of 36 bracket shapes of its
  components changes that.
- CORRECTION to #2785: rs.py's "or with one more `#615` before the fstp" was a simulator artifact. Its rebuild ranks an
  inserted node by its number, so the heights came out wrong. Rebuilt in block order (helpers/s70/rs4.py), no single
  inserted `#615` in region 51 gives the original's order, whether or not the region's last node is pushed out.
  Removing the inner `#615` does, alone or with a node added on 283 of the 384 edges. The real build agrees: a bracket
  round all of U adds that node and still issues `fstp` before `or edx, ecx`.

**Next**:
- Find a natural form with no bracket node for `(x + 1.0f) * 0.5f` in every corner. The original's corners were
  probably written out or produced by a helper, since libGTASA has no lines for the water pass.
- Find a -2 symbol shift that the DWARF doesn't contradict. Only the water pass is free; its locals are all needed by
  the asm or don't count.

Kit: `~/.cache/gtasa-pc/helpers/s70/`:
- rv.py: a variant scorer over rank-drafts, about 2 s each; `MDTOP=1` adds the MaxDelta probe;
- search.py: the line-by-line shape search;
- probe2.py, probe3.py: the helper and difference probes;
- rs4.py: the corrected region simulator.
