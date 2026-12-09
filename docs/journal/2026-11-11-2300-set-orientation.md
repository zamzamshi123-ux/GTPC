# CPlaceable::SetOrientation

## Done

- `CPlaceable::SetOrientation` (439a80, #4) is inline in `Placeable.h`, with Android's body, and matches as the copy
  cheat.cpp emits. Its row is in cheat.cpp's run, as the copy sits between `ClearVehiclePopulationCheats` and
  `DoCheats`.
- `CRoadBlocks::GenerateRoadBlockPedsForCar` calls it again in place of its written-out body (FAKEMATCH #1279): cl
  inlines it there, as the original does, and the other matched callers still match.
- PedGroup.cpp's pad count (#1602) is 6 now, as the header change flipped `AllocateDefaultTasks`'s reload order.

## Learned

- `CVector vec = GetPosition();` gives the original's three loads off the matrix. `m_pMat->GetTranslate()` gives a
  `lea`, and the three floats as a constructor's arguments move the stores.
- A failed full build leaves its exe as `build/gta_sa_original.exe`, which try-func compares against, so every try-func
  after it compares against that build. Copying `deps/compact/gta_sa_compact.exe` back over it (it's the same bytes when
  the build matches) puts it right.

## Left

- Nothing for 439a80.
