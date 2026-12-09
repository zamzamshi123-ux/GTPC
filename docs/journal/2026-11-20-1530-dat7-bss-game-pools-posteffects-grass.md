# 2026-11-20: dat7, the `.bss` of Game.cpp, Pools.cpp, PostEffects.cpp and PC_GrassRenderer.cpp (#2746, #3382)

**Done:** four files' `.bss` sections are the original's and `data-rows.py` placed them. Three of them were the leads
left by pchplace and datall: Game.cpp's `currArea`, Pools.cpp's header inlines, and PostEffects.cpp from c40100.

| file | range | how |
|-|-|-|
| Game.cpp | b728e4-b72940 | Android's definitions in Android's order, `= 0` on five, with `aDatFile`, `gpCar` and `gpBoat` |
| Pools.cpp | b74484-b744e0 | `= NULL` on the seventeen pools |
| PC_GrassRenderer.cpp | c02db8-c03980 | Android's `m_vecCameraPos` defined; three reordered |
| PostEffects.cpp | c3f860-c4031c | Android's members defined, in Android's order, `= 0` on the run after `ms_imf` |

**How:** this is the rule of [2026-11-20-1342](../symptoms/2026-11-20-1342-under-the-precompiled-header-zero-initialised-globals-follow-the-plain-ones-in-definition-order.md).
Under `/Yu`, a global with a zero initialiser comes after the plain globals, in definition order. A header inline that
reads it then doesn't put it last. So the #3382 blocker goes away without putting Entity.h or Pools.h in the
precompiled header:
- **Game.cpp:** the original is `gNumMemMoved` to `bMissionPackGame` reversed, then `currArea`, `gpCar`, `gpBoat`,
  `m_pWorkingMatrix1` and `m_pWorkingMatrix2` in Android's order. With `= 0` on those five, it all comes out in
  Android's order, though Entity.h's `IsInCurrentArea` still reads `currArea`.
- **Pools.cpp:** the original has the pools in Android's definition order, not reversed. With `= NULL` on each, that's
  the order.

**Per file:**
- **Game.cpp:** `CGame::aDatFile[32]` (b728ec) is defined at last. Android's `gpCar` and `gpBoat` are the two unread
  dwords at b72918 and b7291c.
- **PC_GrassRenderer.cpp:** `CGrassRenderer::m_vecCameraPos` (Android's) was in asm. It's the CVector at c02ddc, which
  SetGlobalCameraPos writes. It comes after the header constants, ahead of `PPTriPlantBuffer`, as both are dynamically
  initialised.
- **PostEffects.cpp:** the CPostEffects members that were declared only are defined now. They run from
  `m_bSeamRemoverSeamSearchMode` (c402a8) to `pRasterFrontBuffer` (c402d8), with PC's `m_pGrainRaster` after
  `m_SeamRemoverShiftTopLeft`.
  - `ms_imf`, `m_defScreenXPosn` and `m_defScreenYPosn` are plain globals. They're the 8 unread bytes at c40148,
    between `pe_vertex` and `ms_imf`, in Android's order reversed.
  - `gfFogAngle`, a placeholder for the unread dword at c402e0 (`postEffectsUnreferencedWord`, #3299) and `gfFogRadius`
    end the run. The original has the angle first. Which one is which follows from Fog's reads.
  - PostEffects.h gets `m_defScreenYPosn` and `m_pDmaPkt`, Android's, which cost Camera.cpp's 51a740 its window. Two
    static data members cost Camera.cpp four symbols. Four of the header's #3499 payments make room for them:
    RainDropFilter, InitDMAPkt and SetUpVideoModeForEngine (DWARF-only) and Android's GetZBufferRasterInfo. These had
    no callers. With them gone, Camera.cpp's four fragile functions and Init_overlay.cpp's 5bd830 match again.
    count-windows.py showed 51a740 at -6..-4 with only the two additions, and at -4..-2 after the first two removals.

**Gates:** see the pull request. data-coverage.py on 7e6d864f5 before and after: `.bss` 0x236b4 bytes in 56 files to
0x21f78 in 54. docs/data-map.md isn't generated again here, so as not to clash with #3589's.
