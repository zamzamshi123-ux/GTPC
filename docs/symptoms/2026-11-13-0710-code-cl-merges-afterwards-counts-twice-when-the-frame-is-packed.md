# Code cl merges afterwards counts twice when the frame is packed

Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.

Family: locals

**Symptom:** a draft has the original's instructions and only stack offsets differ, and the frame log
(docs/decompiling.md#the-stack-frame) says a local would need one more reference than the original's code has for
it, or one fewer: two same-size locals are the other way round with the listing's counts saying they should be as
ours are, or two slots of a sorted frame are in the other order with keys a reference apart. Nothing in the local's
own statements can give it.

**Try:** look for code that's written twice in the source and once in the listing. The references are counted before
cross-jumping (the `blocks ... merge` lines of the log come after the `frame` ones), so a statement in both arms of a
test counts its operands twice even though one copy survives, and the same statement after the test counts them once.
Three functions:

- `CPointLights::GenerateLightsAffectingObject` (6ffbb0): the original has Range below Multiplier and Distance below
  the deltas, with 7 references to 8 and 5 to 6 in its code. `Distance / Range` in both arms (`LightMult *= Distance /
  Range;` and `DistScaled = Distance / Range;`) gives each one more, and cl hoists the two copies into the one `fld` /
  `fdiv` between the `cmp` and the `jne` (`merge hoisted n=2`). A sign of it in the listing: instructions of the arms
  sitting ahead of the jump that chooses between them. It matched (FAKEMATCH #2164, as Android divides once).
- `CPed::ProcessEntityCollision` (5e2530): `vecNormal.Normalise()` had been written in each arm of the head-stuck test,
  which an earlier search found closer. cl merges the two `lea ecx, [vecNormal]` / `call`s, so the code is the same as
  with Android's single call after the test, but vecNormal has 19 references instead of 18, and its 20-byte slot's key
  (56 references, 2800) sorted it ahead of an 8-byte slot (22, 2750) that the original has first. With the call written
  once all three slots tie at 2750 and come out in the original's order. It matched.
- `CVehicleModelInfo::CreateInstance` (4c9680, still a draft): pParentFrame needs a third store to be level with
  pClump's 5 references, which Android's `RpClumpGetFrame` in each arm gives, and the log shows the original's two
  slots with it. But the two copies come out with different scratch registers (ecx and edx), so they aren't merged and
  the code is 212 bytes off. Getting the count right is only half of it: the copies have to merge too.

Also from the same function (6ffbb0): a vector whose three members sit between 4-byte locals in the original's frame,
with a 4-byte local above it, isn't a vector. The list is by size first, so a 12-byte local comes after every 4-byte
one; Android's separate `DeltaX`, `DeltaY`, `DeltaZ` (and `DirX`, `DirY`, `DirZ`, each of which takes its delta's slot)
are what the original had.
