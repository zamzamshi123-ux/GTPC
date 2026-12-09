# 2026-11-18: codex2 script banks and camera audio modes

## Done

Continued #3108 on fresh branch `codex2-3108-audio-helper-names` from upstream main `c823395f3`. Both files were claimed before the Android/DWARF audit and scratch preparation.

In `AEAudioUtility.cpp`, used the permitted Android source's named 30-entry `gScriptBanksLookup` initializer, plus `SND_BANK_SCRIPT_NULL` for fallback bank 291 and `SND_BANK_SCRIPT_SCANNER_AREAS` for base bank 147. Checked all 30 named entries position by position against the PC numeric initializer using original DWARF enum values; every value and its order agree.

In `AEAudioEnvironment.cpp`, named camera cases 7, 8 and 16 as `CCam::MODE_SNIPER`, `MODE_ROCKETLAUNCHER` and `MODE_1STPERSON`, and used `AREA_MAIN_MAP` for the explicit zero area comparison. The mode enumerators are directly present in libGTASA's DWARF (for example, DIEs `0x00389c64`, `0x00389c6a`, `0x00389c9a`). Mode 16 is first person; it is not the later M16 first-person mode.

## Validation

All 29 recorded functions passed targeted comparisons (16 utility, 13 environment), including references and initializers. All four repository gates passed:

- Full matching build: `matches`; both compact and patched executable hashes exact, including all 204 source functions passed through SecuROM rewriting.
- `try-func.py --all`: `0 failed`. The VC10 sides of 195 dual functions were skipped because `deps/vc10` is absent; their compact-side comparisons passed.
- Full nonmatching build: linked `build/gta_sa_nonmatching.exe` successfully.
- `report.py --summary`: succeeded and wrote `build/report.json`.

`git diff --check` also passed.

Full builds use the temporary read-only memoization of the original `library_slot` helper during `script_lines`; each distinct result still comes from the original helper. Compilation, linking, SecuROM rewriting and both executable hash checks are unchanged. The function sweep and nonmatching link run independently after matching, using separate outputs, and the report waits for both. Build tools and scratch files are outside this contribution.

## Decided

Reuse existing names and keep the table values, ordering, comparisons and formulas intact. The script-event thresholds, sentinel values, unnamed zone ID and Windows timing placeholders keep their original forms. No new enum declaration or workaround was needed; these existing source/header bindings do not require another symptom entry.

## Next

Submit after all gates pass, then continue the next small proven public-event naming subset on a fresh branch. Tracker ticks are for landed work.
