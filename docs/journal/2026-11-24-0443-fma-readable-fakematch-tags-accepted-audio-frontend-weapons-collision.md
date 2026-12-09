# 2026-11-24: FAKEMATCH tags accepted as readable, Game/Audio, FrontEnd, Weapons and Collision (fma)

**Done.** The maintainer's 2026-11-24 ruling (step 1, see the RenderWare entry of the same morning) for
`src/Game/Audio`, `src/Game/FrontEnd`, `src/Game/Weapons` and `src/Game/Collision`, comments only. With this the step
is done for every folder.

Accepted (32 sites): plain locals and statement orders (#3489, #2335, #2011, #2808, #2443), a plain location-backed
dead store (#3547), SetSoundReference and Min calls (#3473), single brackets and bracketed casts (#2340, #2302's
Apache line, #2329, #2970, #2197/#1766, #2344), a separate assignment, an if/else and an omitted unused local
(#3818), do-whiles (#2970), Radar.cpp's folded constants and declaration scope
(#2504, #2503), hud.cpp's store in each arm (#2197), vecTestPos's plain copy (#2820), a written-out Magnitude (#1164)
and TempColModels.h's `__declspec(align(4))` (#3377).

Kept (unreadable): AEPCBankLoader.cpp's dead block and dead store (#2740); AEVehicleAudioEntity.cpp's seven-deep
bracket nest (#2302); PrintMap's probe call (#2970); ProjectileInfo.cpp's `if (1)` (#2820); Collision.cpp's dead blocks
(#2721); Frontend.cpp's GetSlot body, an inline outside its own header (#3382).

**Next.** The issues: closed where every site is accepted, bodies cut to the kept sites otherwise.
