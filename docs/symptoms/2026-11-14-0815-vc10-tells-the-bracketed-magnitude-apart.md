# VC10 tells the bracketed Magnitude apart from the DotProduct one

Folded into docs/decompiling.md#dual-matches on 2026-11-14.

Family: floats

**Symptom:** a rewritten draft with a `certain` Steam pair, where VC10 (`tools/dual.py --nonmatching --diff`) rounds a
squared length through memory twice before the `sqrt` call and Steam once, and every later stack slot is renumbered
from there:

```
VC10:   fstp [ebp-14h]; fld [ebp-14h]; fstp [ebp-14h]; fld [ebp-14h]; call sqrt
Steam:  fstp [ebp-18h]; fld [ebp-18h]; call sqrt
```

Seen in `CRoadBlocks::CreateRoadBlockBetween2Points` (4619c0, Steam's 466360; 175 normalised instructions off, 31 once
it's fixed) and in the script road block test of `GenerateRoadBlocks` (4629e0, 467280).

**Cause:** Vector.h's `Magnitude()` is `CMaths::Sqrt((MagnitudeSqr()))`, with the squared length bracketed for cl 13
(2026-11-12-1640). cl 13 compiles that like `CMaths::Sqrt(DotProduct(*this, *this))` (the bracketed DotProduct); VC10
doesn't. A bracketed argument at the call gives the extra rounding, and a bracketed return in the callee doesn't. In
4619c0, `Width = X` gives:

| X | VC10 against Steam |
|---|---|
| `Diff.Magnitude()` (the header's form) | 175 off |
| `CMaths::Sqrt((Diff.MagnitudeSqr()))` | 175 off |
| `CMaths::Sqrt(Diff.MagnitudeSqr())` | 31 off |
| `CMaths::Sqrt(DotProduct(Diff, Diff))` | 31 off |

cl 13 gives the same bytes for all four here, because it drops the dead Width. With the header's Magnitude written as
`inline float CVector::Magnitude() const { return CMaths::Sqrt(DotProduct(*this, *this)); }` after DotProduct, Android's
`Diff.Magnitude()` is 31 off too. 4629e0's test then rounds once, as Steam's does. `CPathFind::FindNextNodeWandering`
(451b70, which uses `(a - b).Magnitude()`) stays `dual`. So Steam's Magnitude, and probably 1.0's, is the DotProduct
form, the one the 2026-11-12-1640 note guessed at. The extra declaration still flips matched functions: build.py was
546 bytes off, the first at 46ecf4, in script10.cpp's ProcessCommands1800To1899. So the header keeps its in-class bracketed form for
now.

**Try:** when VC10 has one more `fstp/fld` pair than Steam before a sqrt that came from `Magnitude()`, put this
difference aside. Don't respell the caller to fix it: the caller's text is probably Android's `.Magnitude()`. If the
out-of-class DotProduct Magnitude ever goes into the header, with its pads re-tuned, it removes this difference from
every VC10 comparison at once.
