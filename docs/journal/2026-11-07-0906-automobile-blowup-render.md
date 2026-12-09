# CAutomobile's BlowUpCar, Render and suspension lines

More of #273, from what was released: `BlowUpCar`, `BlowUpCarCutSceneNoExtras`, `TowTruckControl`, `SetupSuspensionLines`,
`dmgDrawCarCollidingParticles` and `Render` match, and `PlaceOnRoadProperly` is a draft.

- `TowTruckControl` isn't Android's: PC reads the gun axis again for each use, and clamps per direction. `MAX` and `MIN` evaluate the
  scaled axis twice, which is why there are four calls. Its speeds and pickup limits are `static const float`, as the rdata
  run after `TOWTRUCK` shows, and a literal 2.0f would come out as `fadd st(0), st(0)`.
- `TOWTRUCK_HOIST_UP_LIMIT` is read as a dword, so it's declared `uint32` here.
- `Render`'s cheat is index 27 in this build, not Android's 0x22 (see `docs/symptoms/`).
- `SetupSuspensionLines`: `int16 nLine` stops cl unrolling the Rhino's loop, and the order of its multipliers is a FAKEMATCH (#930).
- `CMaths::Max(0.0f, x)` and `CMaths::Max(0.4f, x)` are the other way round from Android.

`PlaceOnRoadProperly` is exact but for the rear wheels' second test, where the original keeps `HeightFound` on the x87 stack.
`CAutomobile`'s `if (bHeightFound) ...` chain matched as one `if` followed by `bHeightFound = true`, which is what lets cl
jump past the later test.

`CStoredCollPoly` gets its own header, as `CVehicle` holds two.

Next: `DeadPedMakesTyresBloody` and the rest of what #273 released, and `AddUpgrade` and `AddReplacementUpgrade` once #914 is in.
