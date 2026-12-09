# 2026-11-13: operand-order drafts read through the commute log (opx)

**Done:** read #2115's `commute` lines for the drafts whose difference is a commutative operand order, and looked for
the source change that gives the original's numbers.

- `FxEmitterBP_c::RenderHeatHaze` (4a1940) matches. The pair was prtPos.x (`$29`, rank `03a0`) against C2's temporary
  for the triangles' shared `bottom.x + right.x` (`tv1036`, `0300`). Android's size update with brackets round its
  product, `size.x = size.x + (((rand / 255.0f) - 0.5f) * bias.x)`, renumbers the temporary to `tv1040` (`0400`).
- `CRoadBlocks::CreateRoadBlockBetween2Points` (4619c0), still a draft, 614 -> 296 bytes: TowardPlayerUnit's y stored
  before its x renumbers the two (y $28, x $31) and the test's DotProduct sums z, x, y as the original; with Android's
  order the x and y terms tied on rank and the tie kept y first. What's left is the boxes' `+= GetTranslate()` operand
  order and the cars' z adjustment, where cl 13 and VC10 want different forms.
- `CTaskSimpleFight::FightHitCar` (61d0b0): its #2055 brackets stay. The log shows the float lowering's pointer swap,
  which goes by kind, so no numbering can stand in for them.
- Drafts left, with what the log showed written at the top of their comments: IsApproachable (5ea220, w.z `$21`
  against n.z `$18`; 2592 form combinations, the only one with the original's fDot order adds a frame slot),
  PlayerControlFighter (687530) and CRope::Update (557530) (a vector's y and z numbered in a later pass, set by the whole
  function's code), CPlane::PreRender (6c94a0, DotProduct copies in MAX/MIN, x term ranked mod 8).
- Not operand order at heart: CWeaponEffects::Render (742cf0, slots and scheduling around the one swapped pair),
  CCarAI::UpdateCarAI (41da30, register choice and fsub order, which isn't sorted), CTaskSimpleFight::FightStrike
  (6240b0, the frame is 0x18 short). The swap scanner over nearmiss/abs-gaps2.txt found no other free draft with a swapped pair (71c2b0 and 5f0360 were claimed).

**Learned:** three numbering rules (symptoms 2026-11-13-0431, -0440 and -0517): brackets anywhere earlier renumber
C2's `tv` temporaries one per pair, not the front end's temporaries or split members; a split vector's y and z can be numbered in a later pass, by a
count of the whole function's statements, which brackets don't reach; the order a vector's members are first stored
numbers them, and a rank tie between two terms keeps the incoming order, so one swapped store can turn a sum round.

**Next:** for 687530 and 557530, a statement written with more or fewer inlined calls than the original (anywhere in
the function) is the likely cause; the target counts are in their comments.
