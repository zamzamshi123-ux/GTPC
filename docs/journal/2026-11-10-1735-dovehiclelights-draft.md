# 2026-11-10: CVehicle::DoVehicleLights as a draft

**Done:** `CVehicle::DoVehicleLights` (`6e1a60`, #22), from Android's source, as a draft: 0xed1 bytes against the
original's 0xea0, the same blocks and calls. Placed after `DoHeadLightEffect` in Vehicle.cpp. Its function statics and
the two ZR350 constants have rows in `config/aliases/Game/Vehicles/Vehicle.csv` for the non-matching link.

**Learned:**

- The PC asm's corona code in the head-light arm isn't PC-only: it's `DoHeadLightEffect(1, ...)` inlined, twice, while
  the `DoHeadLightEffect(0, ...)` calls and every `DoTailLightEffect` stay calls. cl does that from Android's source as
  it stands, with the function defined earlier in the file.
- From the asm: `lightsShouldBeOn != bLightsOn` (`cmp al, cl`), the alarm's on arm sets only `bForcedOn` and its off arm
  sets `bForcedOff` first (the original keeps `bForcedOn` in `cl`), and `pCar` is set by an `if` (`xor edi, edi`, then
  `mov edi, esi`), not a `?:` (`setne; dec; and`).
- The ZR350 angle and rate are read from `.rdata` (871e28, 871e2c), which `static const float`s give.

**Decided:** a draft. What's left is register and slot allocation: three byte locals in each other's slots,
`nLightFlags` kept in `ebx` in the original, and the two head-light `AddLight` calls, which the original merges after the
fog argument while ours copy the forward vector through different registers. The draft's comment lists them and what
was tried.

**Next:** the `AddLight` merge is the biggest piece (about 0x30 bytes).
