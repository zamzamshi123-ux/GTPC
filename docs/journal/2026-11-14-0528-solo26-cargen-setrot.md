# 2026-11-14: solo26, CCarGenerator::SetRot

Follows [solo24's note](2026-11-14-0519-solo24-accessor-copies-through-androids-calls.md) on 6f2c30.

**Done:** 6f2c30 is `CCarGenerator::SetRot` (cargen.cpp, #62). PC's body has no `while (Radians < 0)` loop, only
`rot = (UInt8)(Radians * (256 / 2 PI))`, so the loop came out of cargen.h. `Setup` now calls
`SetRot(new_rot * (PI / 180.0f))` as Android's does, in place of the hand-written `new_rot * 0.71111107f`: cl folds the
two constants to that same float, and `Setup` (6f2e50) still matches.

**Learned:** the odd constant in `Setup` was a folded product of two of Android's constants, not a hand-tuned value: a
constant that's "a bit off" from a round ratio is worth checking as a product of the inline's constant and the caller's.
