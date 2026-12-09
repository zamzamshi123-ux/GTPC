# 2026-11-12: Second near-miss pass, Vehicles and Control drafts scoring 0.95 and above

## Done

- `CVehicle::ProcessWheel` (6d6c00, #22): bracketing EVERY call of each inline in turn (a small sweep, one callee name
  at a time) found that `(DotProduct(vecSpeed, vecForward))` turns the second DotProduct's products into the
  original's order (FAKEMATCH #1848). A parentheses search from there kept `fAdhesiveLimit *= (1.0f - ...)`; then the
  old draft's `(fSpeedAlongNormal * fMass)` had to come OUT again and fMassRot's second quotient go in
  (`1.0f / (1.0f / m_fMass + (CrossProduct(...).MagnitudeSqr() / m_fTurnMass))`, as ProcessBikeWheel). The greedy
  couldn't take those last two steps alone: each on its own was no better. After merging main with #1988 (DotProduct
  returns its sum in parentheses), the lone-call bracket is no longer needed and is gone: it still matches.
- `CCarCtrl::DragCarToPoint` (42ec90, #27): RearPoint's x and y with their product terms bracketed,
  `GetPosition().y - (CarLength * VecAlongLength.y * 0.5f)` (found by pg3's product-term candidates as a doubled
  bracket round the whole right-hand side; the product-term form is the natural one and also matches). The old
  draft's comment had it down as pure int/x87 scheduling in the CColLine setup 15 lines further down.
  `CAutoPilot::FramesFloating` is now declared in the matching build. The extra member flips CStats::ConstructStatLine
  and CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks (they follow the count of symbols declared); dropping
  `_pad8a`, an alignment pad the compiler adds anyway (Int16 NumPathNodes at 0x88, a pointer at 0x8c), keeps the count
  as it was and both match again with no pad re-tuned.
- `CQuadBike::ProcessControl` (6cdcc0, #280): the second turn force's offset as `m_pMat->GetForward() +
  Multiply3x3(GetMatrix(), m_vecCOM)` (#1817's GetMatrix-subset sweep over the last four statements' six sites: only
  that one site matters). The valued-locals count had turned one of the two sums but never both; with the accessor
  fixed, the stoppie's resistance can be written as Android has it.

## Learned

- The callee-at-a-time bracket sweep is cheap (one try per distinct callee) and is worth running before a parentheses
  search, since the search's best path can start from it.
- An x-term swap the valued-locals count turns at only one of two sites can be an accessor choice at one site
  (GetMatrix() vs m_pMat): run the subset sweep before probing counts.
- A bracket an earlier pass kept as an improvement can block the match later: retry removing old brackets after any
  new one.

## Left

The other drafts on the list didn't move (a callee bracket sweep, pg3 and the structural forms recorded in each
comment). The sweep script is `lcb.py` in the coordinator's helpers folder (`helpers/p2a/`).
