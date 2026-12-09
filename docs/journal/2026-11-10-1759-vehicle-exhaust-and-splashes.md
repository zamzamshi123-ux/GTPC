# 2026-11-10: CVehicle::AddExhaustParticles matches, DoBoatSplashes as a draft

**Done:**

- `CVehicle::AddExhaustParticles` (`6de240`, #22) matches, from Android's source with PC's differences: the second
  exhaust is a copy of the first with `x *= -1.0f` (`fmul fMinusOne`), the double exhaust test reads the handling flag
  directly (`MF_DOUBLE_EXHAUST`), the bikes' models are an `if` chain on the 16-bit model index rather than a `switch`,
  both `MAX`es take `0.0f` first, and the two thresholds are statics in `.data` (8d367c, 8d3680), under Android's names.
- `CVehicle::DoBoatSplashes` (`6dd130`) is a draft at 0x56a bytes against 0x5c0: the original calls `operator-` and
  `CVector::Magnitude` for the camera-to-boat vector, which this source inlines (weighted 66 against 74). PC has no
  frame counter `% 3` test. Its function statics and the four force constants (read from `.rdata` at 871de0-871dec) have
  rows in `config/aliases/Game/Vehicles/Vehicle.csv` for the non-matching link.

**Learned:** cl divides by a constant as a multiply by its reciprocal here too (`alpha / 255.0f` is `fmul 0.0039215`,
`(80.0f - d) / 30.0f` is `fmul 0.0333`), so a reciprocal in the asm doesn't mean the source multiplies.

**Next:** DoBoatSplashes needs something that raises the two inline weights by about 15% without code: nesting its
tests or returning early didn't, and a sixth test isn't folded.
