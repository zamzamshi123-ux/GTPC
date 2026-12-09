# 2026-11-21: dat14, Main.cpp's .bss, replay's frame counter, Ped/DamageMgr/Bike/handlingMgr .rdata, mblur's .data (#2746)

**Done:**
- **Main.cpp `.bss` (b72c28-b72c88):** Android's globals (Main.cpp:112-125) are defined in Android's order:
  `SkipAllMPEGs`, `g_bUsingAnimViewer`, `gHorZ`, `gColourTop`, `gColourBottom`, `version_number`, `version_name`.
  Under the precompiled header the last defined comes first, so they come out as the original has them: `version_name`
  (b72c28), `version_number`, `gHorZ`, `g_bUsingAnimViewer` (b72c70), `SkipAllMPEGs` (b72c74). The CRGBAs stay after
  the header constants, as before. The 16 bytes at b72c78 have no reader and no name in Android or libGTASA. They're
  defined ahead of `SkipAllMPEGs` as `MainUnusedBss[16]`, named from their place (#3299). event.cpp's `.bss` has the same
  16 unread bytes ahead of its header block (datK). The row grew at its front (`data-rows.py --grow`).
- **replay.cpp (a43240):** `nReplayDisplayFrameCounter` is CReplay::Display's function static. It's its own 4-byte
  section after the file's `.bss`, with restart.cpp's 8-aligned one after it. As a global, it lands inside the file's
  section in every place it can be defined. Defined last, it comes first. Defined first, it lands among `Mode` and
  `aUnusedA4308C`, ahead of the header constants and `CReplay::PlayerInfo`, which ends the section. Same bytes; the
  alias moved to its `__local_` name.
- **Shadows.cpp (c4b6b4):** the 4 bytes are alignment. Shadows' `.bss` (8-aligned, 0xb30c) ends there, and
  CastShadowEntityXY's 8-aligned static starts at c4b6b8. The only reference, in RemoveOilInArea, is aPermanentShadows'
  end bound. The row's size went to its slot, 0xb310.
- **DamageMgr.cpp (871644):** Android's `static const float DAMAGE_ENGINE_THRESHOLD = 220.0f` (DWARF :19) is in the
  original's `.rdata`, after `DAMAGE_THESHOLD`, and nothing reads it. cl drops an unread static const float, so it has
  external linkage here, as `DAMAGE_THESHOLD` has (K).
- **Ped.cpp (86c26c-86c2a8):** the file's own `.rdata` is Android's definition order: the CalculateNewVelocity tweaks
  (1185-1189), PED_MAXFALLINGSPEEDCHANGE (1354), FALL_HURT_* (1935-1939), BIKE_RIDING_SKILL_LIMIT (3393). Our file keeps
  the exe's function order, so they're one block (symptom 2026-11-21-0118). The unread 0.9f (86c27c) is
  `PED_SLOPE_PITCH_RATE_SLOW`, as both returning rates read 86c280. It has external linkage, for the same reason as
  DamageMgr's (K).
- **mblur.cpp (.data 8d5d50-8d5d68):** the 0, 1, 2, 0, 2, 3 ahead of BlurOn and the 1 after drunkColor are the file's
  own `.data`. The section is in definition order, and there's nothing between glass.cpp's and occlusion.cpp's. Nothing
  reads them, so they're named from their use and place (`BlurIndices`, `mblurUnreadData`, #3299).
- **Bike.cpp (871274) and handlingMgr.cpp (872340):** found with the original's bytes once hdr's #3720 put
  `GAME_AIR_RESISTANCE_MASS` in handlingMgr.h. Placed with `data-rows.py`.

**Tried and left:**
- **specialfx.cpp `.data`:** the original's order is m_colDiamond, TrafficLightsSide/Up/Indices, 4 zero bytes,
  Screens8Track, MirrorIndex. The block reorders cleanly, but the zero at 8d5dd4 can't be written. A `= 0` int goes to
  `.bss` under cl and moves every placed `.bss` address of the file, so the zero belongs to some initialised object. And
  m_colDiamond needs a header type change, which is hdr's. Reverted.
- **TaskAttack 86d9c0:** `static const float minSpeed = 0.15f * 0.15f` in MakeAbortable gives the same bytes and its
  own section at 86d9c0, but Android's value is 0.15f. So the form is invented, and it isn't taken over the RV note.
- **dsound.h's GUIDs (859160-8594a0):** they're conversations.cpp's, not dxguid.lib's. `#include <windows.h>`,
  `<initguid.h>` and `<prerelease/dsound.h>` after Camera.h in conversations.cpp give exactly the exe's 52 GUIDs, in
  its order. That doesn't move asm bytes, so it's left as a lead. 859150 (16 zeros, the readers' GUID_NULL) is just
  ahead of them, but no SDK header defines GUID_NULL as data (ks.h only as a declspec struct).

data-coverage.py before and after: see the PR.
