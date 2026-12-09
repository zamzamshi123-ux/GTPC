# An else arm laid out first, and four more one-statement reads from CTrain::ProcessControl

Folded into docs/decompiling.md#closing-a-near-miss on 2026-11-14.

Family: flow

**Symptom:** a draft with Android's text has the original's calls and branches, but the two arms of small `if`/`else`
statements come in the other order (`jl` over the arm that the draft reaches with `jge`), or a float expression has the
original's values with other instructions. `CTrain::ProcessControl` (6f86a0), 87 lines of an aligned diff.

**Try:** write each as the original's code reads, which took it to 23 lines:

- `cmp eax, edi / jl over` with the wrap (`fld total / xor edx, edx`) falling through: `if (NextNode >=
  NumTrackNodes_T) { NextNode = 0; NextDist = Total; } else NextDist = ...;`, where Android tests `<` with the wrap in
  the `else`. All four copies have to change together: the two ahead of the loops alone change nothing, and the two inside the
  loops alone are worse than none;
- the limits' arms the other way round after `test byte ptr [esi+36h], 0F8h / je`: `if (GetStatus() != STATUS_PLAYER)`
  with the other values first;
- a loop's `||` whose first `fcomp` is against the other bound: the operands swapped
  (`PositionOnTrackFront < CurrentDist || PositionOnTrackFront > NextDist`);
- `fld k / fcomp [step]` with the constant stored in the first arm: `MAX(0.01f, CTimer::GetTimeStep())`, the constant
  as the macro's first argument;
- `fld [min.z] / fchs / fadd [limit] / fadd [tz]` where `limit - min.z` gives `fsubr`: the negation is a statement of
  its own and the sum is in the `+=` (`WheelHeight = -WheelHeight; tz += WheelHeight + limit;`). `-WheelHeight + limit`
  assigned to the local first still gives `fsubr`.
