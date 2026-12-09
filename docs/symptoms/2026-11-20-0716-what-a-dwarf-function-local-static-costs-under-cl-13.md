# What a DWARF function-local static costs under cl 13

Family: data

**Symptom:** libGTASA's DWARF says a variable is a function-local static (its DIE before the parameters,
[the DIE-order rule](2026-11-20-0715-a-no-location-dwarf-variable-listed-before-the-parameters-is-a-function-local-static-whose-scope-the-dwarf-cant-show.md)), and you want to know whether declaring it so keeps cl's bytes.

**Try:** it depends on what the static is and whether PC's code reads memory there (sta #3557, sta2 #3562):

- **Unused:** free. cl emits no symbol and no code for it (Cor, nomul, NumCarsGenerated and the others in sta;
  fxEmitter's `axisVertexIndices` and `fadeAreaStart`/`fadeAreaEnd` in FxEmitterBP_c::Render and RenderHeatHaze in
  sta2). It still counts in C1's serial ([11-20-0044](2026-11-20-0044-what-a-pads-unused-local-costs-and-which-zero-code-constructs-cost-the-same.md)).
  Without an initialiser it has no data either: nol4 (#3706) checked the objects after adding
  CGarages::PlayerArrestedOrDied's `static UInt32 GarageToBeTidied;` and HandleBeachToysStuff's `static bool
  bIsFirstBall;`. Only the statics that were already there (Update's `GarageToBeTidied`, `prevBeachBallCreatedPos`)
  were in them, so data placement and coverage didn't change.
- **`static const int` with a constant initialiser:** folded like a `#define`, no `.data` symbol, PC's immediate kept:
  CTaskAllocatorAttack::AllocateTasks' literal 3000 became the DWARF's (404, before the parameters)
  `static const int updatePause = 3000;`, and CTaskAllocatorPlayerCommandAttack's `const int` became `static const int`,
  same bytes.
- **`static const float` with a constant initialiser:** not folded like the int. cl 13 still emits it as data, so
  where PC has the literal as an immediate, the static's data and load make try-func fail. It also costs 2 symbol
  numbers where a local costs 1. A plain `const float` local (or a plain `float`) gives PC's bytes and costs 1. cmk2
  (#4098) measured this on ProcessDWBustedCam1's `bustedDWFOV2`. Its DIE (the DWARF's 7043, no location) comes ahead of
  the parameters, so libGTASA's was a function-local static that clang removed, and Android has `static float
  bustedDWFOV2 = 100.0f;` read once by `FOV = bustedDWFOV2;`. PC stores 100.0f with no such static in its data, so
  ours is `const float bustedDWFOV2 = 100.0f;`, read in the same place (Camera.cpp:2688, 2696). It's a plain form that
  a person would write, so it needs no tag (aud51, #4100). As a local between Camera.cpp's count keys, it was also
  one of #4098's two backed symbols
  ([11-24-1647 (split)](2026-11-24-1647-a-home-for-a-global-the-unit-defines-between-two-of-its-keys-moves-only-the-keys-ahead-of-the-definition-and-cwpredict-misprices-it.md)).
- **Non-const, never written:** a memory load, as for a file static
  ([11-13-1009](2026-11-13-1009-a-literal-where-the-original-reads-a-writable-float-is-a-static.md)); clang drops it
  and leaves it without a location. CHeli::Render's `ROTOR_MOVING_MAX_ALPHA` (DWARF type plain `int`) as `static int`:
  4 functions differ, as cl loads it. So a no-location DWARF static that mobile reads as a constant was a literal on PC,
  unless PC's code reads it from `.data` (Camera's `TimeS` does: 8cccb4).

  Both directions have been seen. **PC reads memory:** the static is PC's too, and Android's literal or plain local
  is just what clang left after folding a static nothing writes. inv (#3711) turned five invented names into the
  DWARF's statics this way, each the same bytes:
  - CPlayerCrossHair::Render's `static Int32 Cor = 8;` (player.cpp:786, 8cdf1c). Android has `gpCoronaTexture[8]`.
  - PreRenderAfterTest's `wobbleDepth` (Ped.cpp:3419, 8d21f0). Android has the folded product, -5.0f.
  - CAutomobile::ProcessEntityCollision's `TEST_CAR_LINE_COL_SUB_CHANGE` (Automobile.cpp:5052, `.bss` c1c214). clang
    dropped its `- 0.0f`, and PC subtracts it.
  - CTaskSimpleGangDriveBy::FireGun's `nDuration = 250` (TaskAttack.cpp:6145, 8d2e90). Android has a local.
  - RenderHighDetailWaterRectangle_OneLayer's `bSkipThis` (WaterLevel.cpp:2122, c278e0). Android has a local.

  **PC has an immediate:** PlayerControlDucked's `TEST_PLAYER_BLEND_RUN_FROM_DUCK_SPEED` is a static by DIE order,
  but PC stores 1.5f as an immediate (688373, 6883a6), and `static float` is 93 bytes off. cl doesn't fold a static
  that nothing writes, so the plain local stays, with an RV note (nol5 #3714, rvn2 #3716; TaskPlayer.cpp:1162-1164).
- **`static const` aggregate:** cl passes its `.rdata` address where PC builds a copy on the stack, so it differs:
  CEntity::CreateEffects' `axisX/Y/Z` (9 functions of Entity.cpp differ), SetupVehicleUpgradeFlags' prefix tables,
  PlayIdleAnimations' `aIdleAnims`, LoadClothesFile's `whitespace`, CastShadowEntityXYZ's `Xaxis` (try-func 70a040).
- **Written:** cl 13 keeps a store to a static. CWaterLevel::CalculateWavesForCoordinate's `Shad1`/`Shad2` (DWARF
  2614/2615, statics) as statics with our stores are 41 bytes off, and without the stores and reads the caller loses its
  slot (5 failed), so the plain locals stay, tagged #3489.

Where a static form differs, PC's text had something else there, and the DWARF static is mobile's; tag it if our form
contradicts the DWARF, as WaterLevel's and Shadows' are.
