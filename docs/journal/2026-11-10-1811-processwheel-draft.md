# 2026-11-10: CVehicle::ProcessWheel as a draft

**Done:**

- `CVehicle::ProcessWheel` (`6d6c00`, #22) is a draft at 0x7a4 bytes against 0x7b0, from Android's source with PC's
  differences: both stop speeds start at `0.0f` and lose their `else` arms (the original loads `fZero` onto the FPU stack
  first thing and stores 0 to the forward one), `-fBurstTyreMod` is `fBurstTyreMod * -1.0f`, the final test takes the
  forward stop speed first, the normalising test is `<= 0.0f` with the `1.0f` arm first, and `fMassRot` divides by
  `m_fMass` itself while the impulse uses the local copy. What's left is registers: `this` and `pWheelState` swap `ebx`
  and `ebp`, and the second `DotProduct` multiplies in another order (y, z, x against z, y, x), which neither argument
  order nor the sum written out moves.
- `CVehicle::ProcessOpenDoor`'s two `(fCurrTime - 0.1f) * (1.0f / 0.3f)` are back to Android's `/ 0.3f`, which gives the
  same bytes: cl multiplies by the reciprocal itself (2026-11-10-1745's entry said the source multiplied).

**Next:** the dot product order, also open in `CWeaponEffects::Render`'s co-op arrow.
