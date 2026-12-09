# 2026-11-20: dat8, VehicleModelInfo.cpp's `.bss` (#2746)

**Done:** VehicleModelInfo.cpp's `.bss` (b4dbe8-b4e754, 0xb6c bytes) is the original's, and `data-rows.py` placed it.
The asm/bss file is gone.

**How (dat7's lead 8):** VehicleModelInfo.h isn't precompiled, as it includes Camera.h, and its in-class bodies touch
four statics first. The original's layout shows that it wasn't precompiled there either. The statics those bodies
touch are in the reverse of the order Android's header has the bodies:

| range | what | how |
|-|-|-|
| b4dbe8-b4e478 | `gStoredMaterials` to `ms_numWheelUpgrades` | the plain definitions reversed, in Android's order |
| b4e478-b4e684 | `ms_compsUsed`, `ms_pRemapTexture`, `ms_vehicleColourTable`, `m_pInfoPool` | touched first by the header, reversed |
| b4e684-b4e6c0 | `gbUseCarColTex` to `initialised` | zero-initialised, in definition order |
| b4e6c0-b4e754 | header constants, `ms_linkedUpgrades` | as before |

- **VehicleModelInfo.h:** GetVehicleColour, SetRemapTexture and GetComponentsUsed are in Android's order. Ours had
  SetRemapTexture with its static and GetComponentsUsed ahead of GetVehicleColour. No count-fragile function moved
  (`try-func.py --all`).
- **The plain definitions** are in Android's order: `ms_numWheelUpgrades` and `ms_upgradeWheels` move ahead of
  `ms_compsUsed`.
- **The zero-initialised run** (class K, #3296) is, in definition order:
  - Android's `gbUseCarColTex` (b4e684, unread on PC, in libGTASA's DWARF), defined;
  - PC's `vehicleTxd`, moved up ahead of the colour table;
  - `ms_pLightsTexture` and `ms_pLightsOnTexture`;
  - three unread dwords at b4e694-b4e6a0, which libGTASA's unit doesn't have. They're placeholders,
    `vehicleModelInfoUnreferencedWord1` to `3`, named under #3299;
  - `gDefaultFindCB`;
  - Android's `maxNumMat1` to `maxNumMat4` and `maxNumDirt` (b4e6a4-b4e6b8), between `gDefaultFindCB` and
    `pMatFxIdentityFrame`, as Android defines them. PC's FindEditableMaterialList doesn't keep them, and nothing
    reads them. They stay `static` as Android has them: cl drops an unread static with no initialiser, but keeps one
    with `= 0` (measured with bss-order.py: `static int32 maxNumMat2;` is gone from the object, `= 0` keeps it in
    place). The three placeholders are static for the same reason;
  - `pMatFxIdentityFrame` and `initialised`.

**Gates:** see the pull request. data-coverage.py before (main, bb5828a13) and after: `.bss` 0x9610 bytes in 37 files
to 0x8aa4 in 36.
