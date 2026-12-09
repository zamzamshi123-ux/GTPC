# An inverse kept with `fst` and reused from its slot is the division written at each use

Folded into docs/decompiling.md#floats on 2026-11-15.

Family: floats

**Symptom:** the original divides once and keeps the quotient on the x87 stack for its first product, storing it on
the way (`fld [1.0]; fdiv [w]; fst [esp+10h]; fmul [pos.y]; call __ftol2`), then multiplies by `[esp+10h]` at the later
uses. The draft has a named local, `float fInvDepth = 1.0f / DEPTH_OF_SECTOR;`, and stores it with `fstp`, loads the
other factor and multiplies by the slot (`fstp [inv]; fld [pos.y]; fmul [inv]`), the product's operands the other way
round. Seen in `sub_5d8590` (5d8590, CustomCarEnvMapPipeline.cpp, a PC-only draft).

**Try:** drop the local and write `(1.0f / DEPTH_OF_SECTOR)` at each use. cl shares the quotient in one of its own
temporaries, which is stored where it's made and ranks above the other factor, so the first use multiplies straight
off the stack: in 5d8590 that and the same for the width took the draft from 443 bytes off to 121, at the original's
size. With or without the brackets round the division the code is the same.
