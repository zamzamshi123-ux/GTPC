# `xor` between two bools is a `^` in the source

Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.

Family: flow

**Symptom:** the original compares two bools (here a bitfield bit and a `bool` set by a float compare) with `xor dl, al;
jne`, where Android's `==` gives `cmp dl, al` (1 byte off). Seen in `CTrain::FindPositionOnTrackFromCoors` (6f6cc0).

**Try:** write the `^`: `if (!(m_nTrainFlags.bDirection ^ bDir))`. In a scratch unit at the game's flags, every other form
gave `cmp`: `==` and `!=` with either side first, `!a == !b`, a `(bool)` cast or a `bool`, `UInt8` or `int` copy of
either side, a `bool` bitfield instead of a `UInt8` one, an empty `!=` arm with an `else`, an early `return`, `*= -1.0f`,
and a ternary (about 20 forms, in place and in the scratch unit). Only `^` gives `xor`, so it is the original's operator, not a workaround (#851 closed).
