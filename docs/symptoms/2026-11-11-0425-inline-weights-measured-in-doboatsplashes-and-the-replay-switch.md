# Inline weights measured in DoBoatSplashes and PlayBackThisFrameInterpolation, and what didn't move them

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.

Family: calls

**Symptom:** two drafts that hang on inlining, the opposite way round: `CVehicle::DoBoatSplashes` (6dd130) inlines
`operator-` and `CVector::Magnitude` at `weighted=66` (early 17), where the original calls them, and
`CReplay::PlayBackThisFrameInterpolation` (45f380) calls `CMatrix::ScaleAll` at `weighted=111` (early 39), where the
original inlines it. The logging compiler's scores for other shapes of the same code:

- DoBoatSplashes' test is `a && b && !c() && d() && (Mission != CRUISE || !(FrameCounter & 2))`. Without the `||` term
  it's 53, without `d()` 40, with only `Mission != CRUISE` as the last term 92, and with a sixth (redundant) term 118.
  The same `||` as `Mission == CRUISE ? !(FrameCounter & 2) : true` scores 92, but compiles to a computed bool
  (`shr`/`not`/`and`), not the original's `test`/`jne`. `!(x && y)`, `(FrameCounter & 2) == 0`, `== false` forms,
  splitting the `||` into its own `if`, a one-case `switch`, and early `return`s all stay at 66. Setting a `bool` from
  the tests and testing it after drops them to 19 to 21.
- ScaleAll's weight grows much more slowly than its early score: as two loops (early 39) it's 86 in `Extract` and
  `ProcessPedUpdate` and 111 in the replay's camera packet; as one loop with three statements (early 103) 117 and 151.
  The camera packet's site stays 1.29 times Extract's whatever ScaleAll's body is, so changing ScaleAll can't make the
  one inline and the others call. In the replay's loop, the site in its `switch` case scores 111 and the same call under
  `if (pPacket[0] == 5)` ahead of the switch 56; the cases' order, a `default:`, the loop as `while (cond)` or `for (;;)`
  don't change it, and without the loop it's 1802. In a small helper with one local matrix it's 76.

**Try:** nothing here closed either one. What's measured: a `||` term weighs less than an `&&` term, a flag set by the
tests makes everything after it hot, and a call in one case of a 20-case switch in a loop weighs about twice what it does
under an `if` in the same loop.
