# Water-cannon audio channels have original enum names

Family: game

**Symptom:** `CAEWaterCannonAudioEntity` spells four channels as indices 0 through 3, and both its sound array and maintenance loops use 4. These are not unnamed private audio-event tags: libGTASA's anonymous enum in `AEWaterCannonAudioEntity.h:26` names them. The enumerator DIEs `0x008e7c28` through `0x008e7c40` give `AE_WATER_CANNON_SQUIRT_1 = 0`, `SQUIRT_2 = 1`, `SPLASH_1 = 2`, `SPLASH_2 = 3` and `MAX = 4` (each with the same `AE_WATER_CANNON_` prefix).

**Try:** put that enum in the owning header and use its names for indices and bounds. `Service`'s first squirt channel plays `SND_GENRL_FRONTEND_GAME_CITY_NOISE_L` from the frontend slot; the second squirt and both splash channels use `SND_GENRL_COLLISIONS_WATER_LOOP` from the collision slot, as Android's source does. All 8 recorded functions in this unit still match after naming these constants.
