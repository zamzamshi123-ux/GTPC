# 2026-11-18: codex2 weather audio names

## Done

Claimed `src/Game/Audio/AEWeatherAudioEntity.cpp` under #3108 and worked in its own checkout, on `codex2-3108-weather-names` from upstream main `b2d7ea2ed`. Replaced bank, slot, individual sound and public audio-event literals with existing names from `Audio/PC` headers; used `AREA_MAIN_MAP` for the two remaining explicit zero area comparisons. No shared header was changed.

Checked 18 audio enum values directly in armeabi-v7a `libGTASA.so`'s DWARF with `llvm-dwarfdump-14`, and compared Android's `src/Code/Audio/AEWeatherAudioEntity.cpp` from `Almamu/gtasa-android-matching`. The rain range is `SND_GENRL_RAIN_DROP01` (2) through `SND_GENRL_RAIN_DROP10` (11). Both city channels use `SND_GENRL_FRONTEND_GAME_CITY_NOISE_L` (0), and both thunder channels use the bank's `_L` sound IDs, as Android does.

Removed the five local `AE_WEATHER_SOUND_*` macros: Android explicitly calls these names ours and unconfirmed. Their private sound tags remain numeric, as do environment masks and constants with no confirmed names. No new FAKEMATCH form was introduced.

## Learned

The weather's public audio-event IDs and private per-sound tags are separate namespaces. The new symptom records the distinction and the available DWARF evidence.

The first baseline build hung on Wine's inherited output pipe, as already documented in the tools table. Restarting this checkout's build with Wine warm cleared it. The unmodified linker-script generator then spent minutes recomputing library-slot lookups. A temporary runner outside the repository memoized calls to the original `library_slot` helper only while `script_lines` ran, for its unmodified, read-only slots dictionary. The original helper still computed every distinct answer: the baseline's first script used 24,519 original lookups and 1,246,903 cached results, taking 59.28 seconds. Compilation, linking, SecuROM rewriting and both executable hash comparisons were unchanged. Both baseline hashes passed. No build-tool changes or scratch files are part of this contribution.

## Validation

The targeted `try-func.py src/Game/Audio/AEWeatherAudioEntity.cpp` comparison passed all 14 recorded functions, with `0 failed`; the reference listing was reviewed. All four repository gates passed:

- Matching build: `matches`, both compact and patched executable hashes exact, including all 204 source functions passed through SecuROM rewriting.
- `try-func.py --all`: `0 failed`. The VC10 side of 195 dual functions was skipped because `deps/vc10` is absent; their compact-side comparisons passed.
- Nonmatching build: linked `build/gta_sa_nonmatching.exe` successfully.
- `report.py --summary`: succeeded and wrote `build/report.json`.

Both full-build invocations used the temporary read-only lookup memoization described above. `git diff --check` also passed.

## Decided

Use only names backed by the permitted Android source and DWARF. Keep the private weather tags numeric rather than promote unconfirmed descriptive names. Keep this PR limited to one source file and its written records.

## Next

Submit the verified changes under #3108. Other Audio files remain available; tick this file's tracker only after the PR lands.
