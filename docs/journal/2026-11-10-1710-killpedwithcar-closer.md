# 2026-11-10: CPed::KillPedWithCar's draft from 0x10c8 bytes to 0xfc4

**Done:** reworked the draft of `CPed::KillPedWithCar` (`5f0360`, #237). It's now 0xfc4 bytes against the original's
0xfc0: the same instructions and blocks, but for one more stack slot (`sub esp, 0xcc`), which moves most `[esp+N]`, and
one spot of scheduling in `ApplyForce`'s arguments.

**Learned:**

- The inlining the last draft couldn't get (five helpers the original calls) came from the first statement: testing the
  task type after the `if` that reads it, as a local with a value, raises every later call site's `weighted` score
  ([symptom](../symptoms/2026-11-10-1710-a-value-tested-after-its-if-raises-every-later-inline-weight.md)). The weights
  were uniformly 2-3x low, which pointed at something before all of them.
- The arms of the hit test share their tails in the original. Setting `nHitType` before the common audio call, and not
  setting it where it keeps its declared value, gave that
  ([symptom](../decompiling.md#conditions-switches-and-branch-layout-flow)).
- Smaller ones, each from the asm: `pVehicle == FindPlayerVehicle(...)` (`cmp edi, eax`), `rand() & 255` (`and eax,
  0xff`), `AffectsPed(this)` without `== true`, the bike's scale as an `if`, and a separate local for the rise distance,
  which the middle arm copies `fVehicleFront` into (its name is a placeholder).

**Decided:** kept it a draft. Putting `nHitType = WEAPONTYPE_RAMMEDBYCAR;` back after the bounce's audio gives the
original's frame size with one extra store, so the slot looks like cl's symbol numbering; moving declarations and a
temporary `CVector2D` didn't help, and a pad would be a FAKEMATCH.

**Next:** the extra slot. The original's slots: nUDLR at `[esp+13]`, the side test's two floats at `[esp+14]` and
`[esp+18]`, vecDelta at `[esp+1c]`; ours has vecDelta at `[esp+20]`.
