# A global made file-static keys its initialiser by its C name

Family: tools

**Symptom:** a global with a dynamic initialiser becomes a file `static`, and its `_$E` row no longer names anything in
the file. In #3398 TimeCycle.cpp's two globals

```cpp
Int16 CurrentOldWeatherType = CWeather::OldWeatherType;
Int16 CurrentNewWeatherType = CWeather::NewWeatherType;
```

became libGTASA's file statics (`_ZL10oldWeather`/`_ZL10newWeather`, TimeCycle.cpp:180):

```cpp
static Int16 oldWeather = CWeather::OldWeatherType, newWeather = CWeather::NewWeatherType;
```

config/matched had their initialisers (84e7e0, 84e7f0) as `_$E[?CurrentOldWeatherType@@3FA]` and
`_$E[?CurrentNewWeatherType@@3FA]`. The new keys aren't the decorated `?oldWeather@@3FA`: a file static goes by its C
name, `_$E[_oldWeather]` and `_$E[_newWeather]`, like the file's `_$E[_G_fGravity]` and `_$E[_GAME_VELOCITY_CONST]` rows.

**Try:** re-record each initialiser under the C-name key:

```sh
python3 tools/try-func.py src/Game/Core/TimeCycle.cpp 84e7e0 --symbol '_$E[_oldWeather]' --accept
```

`--accept` rewrote the existing config/matched row in place and added the alias row
`__local_src_Game_Core_TimeCycle__oldWeather,unk_b7cb20`. It left the old `?CurrentOldWeatherType@@3FA,unk_b7cb20` and
`?CurrentNewWeatherType@@3FA,unk_b7cb24` rows in config/aliases, which were deleted by hand.
