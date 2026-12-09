# 2026-11-15: fixup4, libGTASA's operand order over the units fixup3 skipped

**Done**
- Ran `tools/line-diff-fixup.py`, then helpers/fixup2's opord.py/opord2.py (copies in helpers/fixup4/, with `showop.sh`,
  which prints the columns of every flagged statement, and `cols.py`, which lists a unit's col/merge hunks with our
  text), over every `matching` function of 40 bytes or more in Vehicle, Physical, World, Collision, ColStore, Weapon,
  garages, pathfind, Population, TaskGoTo, TaskAttack, PedIntelligence, Events and streaming (1537 functions, 1251
  compiled). fixup3 had skipped them for recent commits; those commits were our own merged PRs. Each swap was worked out
  from the columns, checked by try-func over the whole file, and the full build matches with all of them.
  - Vehicle: ApplyBoatWaterResistance's three drag lines, SetTransmissionRotation's `(l + r) * 0.5f`, ProcessBoatControl's
    `nWaveHit * fWaveAudioMult`, DoBoatSplashes' `0.3f + mult * 2.0f`, DoSunGlare's `1.4f * MIN(...)`, DoHeadLightBeam's
    `32.0f * (1.0f - Abs(dotProd))`, both head-light reflections' `(lightPos.y + lightShift) * frontX` (and Y), the light
    intensities `0.2f + dotProd * 0.5f` / `0.3f + ...`, and ProcessOpenDoor's close duration as Android's
    `fDurationCloseDoor` local (libGTASA has its own row; the open duration has none, so it stays inline).
  - Physical: the two `1.0f / (1.0f + MAX(...) * 0.0002f)` mass sums, ProcessCollision's `SetTimeStep(i * fStepTime)`.
    World: RepositionOneObject's `0.5f * (min + max)`. Collision: ProcessSphereTriangle's three
    `Sqrt(fToLineDist * fToLineDist + Sqr(fDistanceToPlane))`.
  - Weapon: the doom-aiming distances with the vertical square first, the target screen coordinates as
    `/ (0.5f * RsGlobal.screenWidth) - 1.0f` (libGTASA's `*` one column before the conversion, `-` exactly 14 after),
    FireM16_1stPerson's camera shake with the random term first.
  - pathfind: FindStartPointOfRegion as `-PATH_MAP_HALF_WIDTH + Region * PATH_MAP_AREA_SIZE`, OneWayLaneOffset's
    `0.5f + Width / 86.4f`, the node distances' `0.3f * (...)`, `0.2f * CalcDistToAnyConnectingLinks(...)` and
    `3.0f * CMaths::Abs(...z...)`, the script coordinates' `(2.7f + Width / 16.0f)` (the gap is exact).
  - Population: every `FindGroundZFor3DCoord(...) + k` as `k + FindGroundZFor3DCoord(...)`, the creation distances with
    the constant first, and ManagePed's `65.0f * GenerationDistMultiplier * PedCreationDistMultiplier()`, which is
    Android's form with PC's 65 and compiles the same as our reassociated product.
  - TaskGoTo: both CalcGoToTaskType's `1.0f + (dot + 1.0f) / -1.707f`. TaskAttack: CreateSubTask's radius as
    `fMaxRadius + (fMinRadius - fMaxRadius) * (fTimeLapsed - fMinTime) / ...` (the time bracket on the right, as the
    `-` follows the `*`), the attack time's `0.3f + 0.7f * (...)`. garages: the two door heights with `+ BaseCoors.z`
    last (the `+` comes after both products in the columns; the tx line keeps it first, as its columns do).
  - line-diff: every changed statement's flagged inversion went; the extra hunks are `=` hunks becoming our own
    same-count `col` offsets (e.g. FireM16_1stPerson's shake: ours [9 34 45 50 53 83 90 96], libGTASA's
    [3 28 39 44 47 84 91 97]).

**Not changed**
- Sector and angle conversions (`x / 50.0f + 60.0f`, `* 180.0f / PI`, the DiCo lines): the macro agent's line of work
  (#2613 landed while this ran). Collision's `/ 128.0f` vertex loads sit at one column too (an inline or macro), left.
- Columns that no spelling of ours fits: ProcessBoatControl's ApplyMoveForce product and wave-hit product, the Va2
  restitution lines (`*` four columns before the `-`), DoHeadLightEffect/DoTailLightEffect's PC-only lightSizeMult
  product, ApplyCollision's ReportCollision argument and the ambient-light product (both at one column),
  CanPedJumpOutCar's squares (same shape, only clang's order differs), the FAKEMATCH-tagged spring products.
- Events, ColStore and PedIntelligence had no float statement whose order differs from libGTASA's.
