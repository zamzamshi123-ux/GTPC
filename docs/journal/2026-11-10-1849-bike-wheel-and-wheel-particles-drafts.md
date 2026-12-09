# 2026-11-10: CVehicle::ProcessBikeWheel and AddSingleWheelParticles as drafts

**Done:**

- `CVehicle::ProcessBikeWheel` (`6d73b0`, `sub_6d73b0`, #22) is a draft 5 bytes off: one `mov edx, esp` before
  `ApplyMoveForce` is scheduled after three `fstp`s where the original has it before them. On the way: Android's
  separate `mass < 500` and rcbandit arms put `fDriveDeceleration` on the x87 stack as the original has it, and Android's
  one-line declaration of the two stop speeds gives the original's order of squares (two symptoms).
  `eBikeWheelSpecial` gained Android's other four values, under `#ifdef NONMATCHING` while only the draft uses them.
- `CVehicle::AddSingleWheelParticles` (`6de880`, #22) is a draft 24 bytes off, all in one spot: the order of a `fst` and
  a load of `m_lightingFromCollision` after the `m_blue` call in the spinning case. The original calls the
  vector-by-float, `+=`, `-=`, `-`, `Magnitude` and `GetRandomNumberInRange` out of line and so does this, with no
  inliner tuning. The PC differences are in the draft's comment; the one worth knowing is that the particle count is
  `MAX(1, ...)`, as the `if` clamp gave another branch shape.

**Next:** both are scheduling-only; the rest of #22's large functions still in asm are `sub_6dd6f0` (0x870, no caller
found in the asm, possibly `DoSunGlare`).
