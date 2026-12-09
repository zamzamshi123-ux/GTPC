# A formula repeated through a file can be a macro whose parentheses one call needs

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.

Family: floats

**Symptom:** one use of a formula the file writes many times needs redundant parentheses to match (its neighbours'
pushes or loads land on the wrong side of an `fadd`), while the other uses match without them. Seen in
`CWaterLevel::ScanThroughBlocks` (6e6d10), whose frustum points need `((x / 500.0f) + 6.0f)`, the world-to-water-block
formula that `TestLineAgainstWater` and `GetWaterLevelNoWaves` write as `x / 500.0f + 6.0f` (#1679).

**Try:** one function-like macro for the formula, with its own parentheses, used at every place the file writes it.
`#define WATER_BLOCK_COORD(a) (((a) / 500.0f) + 6.0f)` (a placeholder name) matched all three functions. Parentheses
inside a macro's body are its natural form (docs/symptoms/2026-11-11-1435), and the macro has to fit every user, which
is the check: `((a) / 500.0f + 6.0f)`, `(a / 500.0f + 6.0f)`, `((a) * (1.0f / 500.0f) + 6.0f)` and an inline function
(with or without parentheses round its return) were 30 to 44 bytes off in ScanThroughBlocks.

**Not the same:** a header inline's return in parentheses has to fit every file that includes it. `DotProduct`'s
return in parentheses in Vector.h matches the five call sites that need `(DotProduct(...))` (#1713, #1719, #1763,
#1776, #1782), but reorders the y and z terms of a dot product in `CVehicle::ProcessBikeWheel` (6d73b0) and flips
three more functions, so the original's DotProduct has none.
