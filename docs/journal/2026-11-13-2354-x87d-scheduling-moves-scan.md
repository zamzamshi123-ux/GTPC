# 2026-11-13: the x87 moves scan, second pass (x87d)

**Done**

- Rebuilt the scan: `mv.py --moves` (a register-masked sequence diff that pairs an instruction moved by up to four
  places next to an x87 one) over every game draft, compiled with the logging compiler (381 pairs in 41 drafts).
- `CBike::ProcessControl` (6b9250): the two instructions at 6b96db were the end of a capped scheduler region (82 nodes
  from the turn resistance's `fld` to `mov edx, $T`). Android's `TurnResistance.x *= 1.0f / (1.0f + ...)` (and `.y`)
  for the draft's `/=` has a bracket round each sum, one `#615` node each, so the region ends at `sub esp, 12` and the
  next region issues the TurnResistance copy's loads before `mov ecx, esp`, as the original does. 13 -> 7 masked
  instructions, 1377 -> 1372 bytes; with the 8 dummies free1/free4 measured it's 4 bytes (only the first wheelie
  chain's `m_fBarSteerAngle` left), so the missing symbol count is still the gap. The same shape as `ProcessBoatControl`
  in symptom 2026-11-13-0353, so no new symptom.
- `CCover::Update` (6997e0) and `CAutomobile::PlaceOnRoadProperly` (6af420), the scan's unopened candidates: their pairs
  are the square order (commute) and the rear test's x87 stack use, not scheduling. One-line notes in their comments.

**Learned**

- Most of the scan's pairs aren't scheduling: x terms turned round (commute: 4619c0's `+= GetTranslate()`, 426ef0's
  node pairs, 6c94a0's DotProducts), x87 stack use (6af420, 6ea260's floor pairs), or structure (720640, 6e1a60).
- `CPlane::PreRender` (6c94a0): the Harrier test's two loads tie in priority (40960) and the block order decides it (the
  limit's `movsx` is node 6, the member's `movzx` node 7); no bracket or node lever reaches an integer compare's load
  order.
- `CRoadBlocks::CreateRoadBlockBetween2Points` (4619c0, 461f4a): the join block after the RandomRot arms starts with the
  sunk `fstp`, and `lea ecx, OurMat` co-issues with it in cycle 0; the original issues the reload of RandomRot first.
  The sinking happens in both, so the difference is elsewhere (not found).
- Mechanism 2 (a `?:` argument to an inline setter): the game drafts have no such call outside Camera.cpp where
  Android's text isn't also a `?:` (ProstituteSolicit's ApplyTurnForce arguments are Android's own ternaries; the rest
  are float `MIN`/`MAX` into `CMaths::ASin`, or assignments, not setter arguments).
- `RenderStoredShadows` (70a960): bracketed casts `((float)(VX))` in the corner macro turn the dot products round
  (65 -> 183); a bracket round Brightness or `(1.0f / SideSqr)` adds no node there.

**Next**

- 6b9250: the ~8 symbols the original has more (with them, one product order left).
- Helpers (worktree `.wt/x87d/build/x87d/`): mv.py, regs.py (now strips the log's CRs), var.py, side.py, lc.sh, lcall.sh;
  moves.txt and rank.txt are this pass's output.
