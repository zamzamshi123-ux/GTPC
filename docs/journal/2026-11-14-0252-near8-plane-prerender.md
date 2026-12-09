# 2026-11-14: near8, the hydraulics test of CPlane::PreRender and IsApproachable's symbol numbers

## Done

- **CPlane::PreRender (6c94a0)** matches (FAKEMATCH #2371). The 8 bytes left after #2365 were the Harrier hydraulics
  test's two loads. The sched log has them tied (prio 40960, region of 10 nodes) with the global's `movsx` first in the
  block, so the block order, not the scheduler, decides. A probe file showed the order flips with an earlier read of
  the member: the member's address is then a CSE temporary (tv2168, from the fNozzleAngle line) and the compare's
  operands are evaluated by rank, where `[tv2168+0]` (0 mod 4) ranks below the global (symptom of this time). A bracket
  in any earlier statement (the propeller product or the elevator RHS) makes it tv2169 and the whole function matches
  with the ten unused ints kept (0-9 ints with the bracket leave 19-1161 bytes). Not natural: DEGTORAD for the five
  angles (lone-load brackets add no C2 temporary), Android's elevator text (folds the negation into the constant),
  Android's fAngle splits (move the frame), the other four orders of the propeller product's factors. Android's DWARF
  lists no local the draft lacks, so the bracket and the ints carry the tag.

## Looked at, not changed

- 5ea220 IsApproachable: with fDot as DotProduct, n.x and w.z are first-pass symbol numbers and n.z and w.x later-pass
  ones, so no count of front-end symbols changes `2 w.z + n.z` against `w.x + 2 n.x` (worked out in its comment; 1-19
  ints at the top and 1-15 before fDot give 4 or 15 bytes). That form also sums fDist's products in another order.

## Learned

- The logging compiler's commute lines don't cover integer compares, but the compare's operand order uses the same
  ranks: read the rank of the earlier `(cvt [tvN+0])` line to see which way it will go.

## Helpers

- `build/n8/` in the near8 worktree (not committed): lc.sh (logging compile), vr.py and tvp.py (variant runners;
  tvp.py prints try-func bytes and the tv numbers of chosen lines), t1.cpp/t2.cpp (the compare probe).
