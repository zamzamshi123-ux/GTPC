# 2026-11-09: Four CDarkel drafts as equivalent (#35)

**Done:** `FrenzyOnGoing`, `ThisPedShouldBeKilledForFrenzy`, `ThisVehicleShouldBeKilledForFrenzy` and
`FindTotalPedsKilledByPlayer` are recorded with `--equivalent`. The first three differed only in `cmp ax, 1` and
`cmp ax, 4` being `66 83 F8 imm8` in the original where cl gives `66 3D imm16`, and the last in an `lea`'s base and
index; the crack moved all four, and `--equivalent` takes those as the same instruction. Source unchanged but for leaving
`NONMATCHING`.

**Learned:** `--equivalent` accepts the short `cmp ax, imm8` form against cl's `66 3D imm16` in a moved function, so a
draft that's only that is done.

**Left:** `DrawMessages` (a real scheduling difference) and the four `sub_43E0xx`, as before.
