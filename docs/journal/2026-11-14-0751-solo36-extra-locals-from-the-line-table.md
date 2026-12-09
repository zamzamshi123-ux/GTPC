# solo36: the extra locals of #2387 and #2397, read from the original's line table

Taken: #2397's SizeY, fAngle and pEntity, and all ten of #2387. ParseToken's and AimGun's locals (#2397) were left out,
as they sit on CMaths::Min/MIN, which solo31 and solo38 are changing. #2396 was skipped.

## What was done

Seven locals are gone, each replaced by what the original's DWARF and line table show
(docs/symptoms/2026-11-14-0751-*). The whole build still matches:

| Site | Now |
|---|---|
| CTrailer::PreRender fAngle (#2397) | `fRotCarbAngle = PropRotate = PropRotate - MAX(...) * GetTimeStep();`, passing fRotCarbAngle |
| CPlane::VehicleDamage pEntity (#2397) | `pDamageEntity = GetDamageEntity();` ahead of pVecDamagePos |
| CClothesBuilder::RequestGeometry fullKey (#2387) | `key = CKeyGen::AppendStringToKey(key, ".DFF");` |
| CTaskInteriorGoToInfo::CreateNextSubTask / CreateFirstSubTask angle (#2387) | `heading = Get...; heading = LimitRadianAngle(heading);` |
| CPopulation::TestSafeForRealObject list (#2387) | the DWARF's `CRepeatSector &rsector` |
| CWeaponInfo::GetWeaponReloadTime Time (#2387) | the DWARF's `int32 nMaxReloadSampleTime`, the else-if chain kept (DWARF: one getter per test, every other line) |

Left, with what was found:

- CCoronas::Render SizeY (#2397): the original's line 779 has Android's text, both products in the call. tvwhy:
  without the local, Size's `[tv2100]` ranks last. Any shift that isn't a multiple of 4 turns the product round (the
  local gives tv2107). The DWARF's `const bool8 bUseClipper` local, used or not, moves nothing. Android's truthy
  `FadedIntensity || Intensity` (or the later `if (FadedIntensity)`) gives tv2103 and the right product, but `jne`
  where the original has `ja`, so the original's tests are `> 0`. The +1 to +3 nodes come from somewhere else ahead.
- CInterestingEvents::Add vPos (#2387): the x product's `[$T303]`/`[$T307]` need every `$` shifted by +1 to +4. The
  DWARF's eExistingType and iExistingPriority locals would add 2, but they change the loop's code (478 bytes).
- CQuadBike::ProcessControl fTemp (#2387): the original's line 130 is one statement with no local. The difference is
  a later `$T` sum (the second ApplyTurnForce's x). The DWARF's `TurnOffset` local, with or without vecForce, doesn't
  turn it round.
- CPedGeometryAnalyser::ComputeClearTarget fRadius (#2387): the original loads ms_fPedNominalRadius once for
  operator*=. Ours reloads it for every multiply. `(ms_fPedNominalRadius)` (line 2114's column is one past the name's
  start) changes nothing.
- FxEmitterBP_c::Render vecPos (#2387): Android's `CVector(m_pos) - CVector(m_vel) * GetTimeStepInSeconds()` (the
  DWARF's operator order) differs in where the m_pos pointer comes from (109 bytes). With `CVector(camMat->pos)` as
  well, the frame changes.
- CMenuManager::DrawContollerScreenExtraText ComboColour (#2387): the DWARF's function-level `ErrText` (line 992, no
  location, PC-only code) taking the combo text still differs by 58 bytes with the CRGBA in place.

## Learned

The line table's columns can tell apart forms that the DWARF's locals alone can't. A chained assignment, a reassigned
parameter or a statement split over two lines has its own columns, and each of these took the place of an extra local.

## Next

The six locals left need numbers (`tv`/`$`) or loads that no supported form found yet. The Coronas and QuadBike
products may move once solo38's if/else CMaths::Min/Max land, as both functions use MIN ahead of the spot.
