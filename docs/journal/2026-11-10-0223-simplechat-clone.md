# CTaskSimpleChat's Clone and IsInterruptable (#219)

**Done:** TaskAnims.h's `CTaskSimpleChat` now has Android's inline `Clone` and `IsInterruptable` (PC's vtable has no
`Serialize`), and TaskPartner.cpp's copies of both match: `Clone` (`5f65e0`, with its eh funclet) and
`IsInterruptable` (`5f6650`). PedGroup.cpp emits neither, as its `new CTaskSimpleChat` is in a draft.

**Left:** the rest of #219, as before.
