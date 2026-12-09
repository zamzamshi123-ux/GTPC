# 2026-11-30: weather's ~CAEWeatherAudioEntity is user-declared, as libGTASA's DWARF has it (#4417)

**Done:** `~CAEWeatherAudioEntity() {}` declared in the class, right after the constructor, in AEWeatherAudioEntity.h,
and weather.cpp's invented `WeatherAudioEntityDestructorUser` (FAKEMATCH #4417) removed. weather.cpp is back to its text
before #4419.

**Learned:**
- libGTASA's arm64 DWARF declares `~CAEWeatherAudioEntity` at AEWeatherAudioEntity.h:45, right after the constructor
  (:44), and the member DIE has no `DW_AT_artificial`. A destructor the compiler made would have it, as `~CBuilding`
  has. So the destructor was user-declared, and Android's header leaves it out.
- cl 13 writes a user-declared inline destructor at its definition, like any other in-class body: in weather.cpp that's
  AEWeatherAudioEntity.h's include, ahead of weather.h's precompiled IsCloudy (72a400). An implicit one goes after its
  first user's declaration (imp2's G1), and here that's `m_WeatherAudioEntity`'s definition, after them.
- How late can the first user come? Moving m_WeatherAudioEntity's definition across weather.cpp's include lines puts
  the copy in place as far down as General.h, and out from Pad.h on. The `.bss` is the same only from Vehicle.h on, so
  no definition place does both.
- With AEWeatherAudioEntity.h precompiled (ahead of weather.h, as Android's weather.h includes it), the constructor comes
  out too early too: 3 copies out. So the original parsed the class in the unit, as ours does.

**Decided:** this is a backed form with the same bytes. The tag and its issue go.
