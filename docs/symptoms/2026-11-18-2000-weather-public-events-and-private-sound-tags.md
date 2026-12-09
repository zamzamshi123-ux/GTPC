# Weather public events and private sound tags

Family: game

**Symptom:** `CAEWeatherAudioEntity` uses public audio events (`141`, `143`, `144`) as volume-table indices, but also uses private `CAESound::m_AudioEvent` tags (`1` through `5`). Android's `AEWeatherAudioEntity.cpp` explicitly marks its `AE_WEATHER_SOUND_*` macros as names ours, unconfirmed. They are not evidence for naming the private tags.

**Try:** use the DWARF's `GameAudioEvents` names for `AUDIO_EVENT_THUNDER = 141`, `AUDIO_EVENT_RAIN = 143` and `AUDIO_EVENT_CITY_NOISE = 144`, and keep the private tags numeric. `SoundBankSlots`, `SoundBanks`, `GENRL_RAIN`, `GENRL_FRONTEND_GAME` and `GENRL_EXPLOSIONS` also supply confirmed bank, slot and sound names. In PC's `AEWeatherAudioEntity.cpp`, these replacements and removal of the five unconfirmed macros keep all 14 recorded functions matching, including references and exception funclets.
