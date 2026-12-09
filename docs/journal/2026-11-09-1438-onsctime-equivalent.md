# 2026-11-09: COnscreenTimer::AddCounter as equivalent (#45)

**Done:** `COnscreenTimer::AddCounter` (44cda0) is recorded with `--equivalent`. Its draft differed only in an `lea`'s
base and index and the 5-byte form of `push 10`, and the crack moved the function. Source unchanged but for leaving
`NONMATCHING`.

**Left:** `ProcessForDisplay` (an inlining difference) and the rest of #45, as before.
