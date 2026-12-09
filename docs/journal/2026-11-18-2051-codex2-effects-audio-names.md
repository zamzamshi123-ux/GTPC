# 2026-11-18: codex2 effects audio names

## Done

Claimed the three small effects emitters under #3108: `AEFireAudioEntity.cpp`, `AEExplosionAudioEntity.cpp` and `AEWaterCannonAudioEntity.cpp`. Worked on `codex2-3108-effects-audio-names` from upstream main `67724cd77`, in the isolated codex2 checkout.

Named the fire, vehicle-thrust, collision-water, frontend and explosion bank/slot/sound IDs using existing `Audio/PC` enums. Named `AUDIO_EVENT_EXPLOSION`. Added the DWARF's anonymous `AE_WATER_CANNON_*` index enum to its owning header, and used its names for sound channels, loop bounds and the sound array's length.

Compared the permitted Android files from `Almamu/gtasa-android-matching` and checked enum values directly in armeabi-v7a `libGTASA.so`. The water-cannon enumerators are DIEs `0x008e7c28` through `0x008e7c40`: two squirt channels, two splash channels and `AE_WATER_CANNON_MAX = 4`. The collision water loop is sound 3, vehicle thrust is sound 26, explosions are bank 52/slot 4, and the shared vehicle bank is 138/slot 19.

## Learned

Android explicitly keeps Fire's public event numbers as raw integers because its unit has no `GameAudioEvents` enum; their verified names were added as comments, retaining those numbers. Android's `fxSystem.h` explicitly calls `FX_STOPPED` and related status names ours and unconfirmed, and the DWARF does not name them. Those play-status values, the private per-sound tags and environment masks remain numeric.

The water-cannon sound channels do have original enum names, unlike those private fire sound tags. The symptom records their values and the banks used by each channel.

## Validation

All 17 recorded functions passed targeted comparisons before and after the naming changes (7 fire, 2 explosion, 8 water cannon). The reference listings were identical; the only log differences were the compiler's file banners. All four repository gates passed:

- Full matching build: `matches`, both compact and patched executable hashes exact, including all 204 source functions passed through SecuROM rewriting.
- `try-func.py --all`: `0 failed`. The VC10 sides of 195 dual functions were skipped because `deps/vc10` is absent; their compact-side comparisons passed.
- Full nonmatching build: linked `build/gta_sa_nonmatching.exe` successfully.
- `report.py --summary`: succeeded and wrote `build/report.json`.

`git diff --check` also passed.

The full builds use the same temporary runner as the previous weather batch: only repeated read-only `library_slot` calls during `script_lines` are memoized, with the original helper computing each distinct answer. Compilation, linking, SecuROM rewriting and executable hash checks are unchanged; build tools and scratch files are outside this contribution.

## Decided

Use proven bank/sound and channel names, and preserve the original expressions and flow. No FAKEMATCH form was introduced. Keep the owning header's enum visible to its consumers and check the whole build for symbol-count effects.

## Next

Submit this batch after all gates pass, then continue the already-claimed door/global-weapon audio batch on a fresh branch. Tracker boxes are updated only after their PRs land.
