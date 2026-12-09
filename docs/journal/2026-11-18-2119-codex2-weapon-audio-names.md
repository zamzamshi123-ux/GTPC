# 2026-11-18: codex2 weapon audio names

## Done

Continued #3108 on fresh branch `codex2-3108-weapon-audio-names` from upstream main `89a2f6d42`, after submitting the frontend/engine batch. The file was claimed before its Android/DWARF audit and scratch preparation.

Named the weapon, vehicle, collision and chainsaw bank/slot bindings; direct sound IDs, the gun-layer arguments, reload selections and public weapon audio events. Removed the redundant local `AREA_MAIN_MAP` and `VEHICLE_TYPE_PLANE` macros so those references use the confirmed enums already included from their owning headers. Existing private sound categories, state enums, environment masks and `-1` sentinels retain their forms.

Compared the permitted Android `AEWeaponAudioEntity.cpp`, and derived names and values directly from the original DWARF's bank-specific sound enums and public `GameAudioEvents`. In particular, flamethrower trigger samples use the weapons bank while its thrust layer uses the vehicle bank; chainsaw sounds use bank 36 in slot 40 (`SND_BANK_SLOT_PLAYER_ENGINE_P`). The helpers and reload choices use the names already in `Audio/PC/Sounds.h`; no new enum declaration or workaround was introduced.

## Validation

All 24 recorded functions passed the targeted comparison, including reference listings and exception funclets. All four repository gates passed:

- Full matching build: `matches`; both compact and patched executable hashes exact, including all 204 source functions passed through SecuROM rewriting.
- `try-func.py --all`: `0 failed`. The VC10 sides of 195 dual functions were skipped because `deps/vc10` is absent; their compact-side comparisons passed.
- Full nonmatching build: linked `build/gta_sa_nonmatching.exe` successfully.
- `report.py --summary`: succeeded and wrote `build/report.json`.

`git diff --check` also passed.

Full builds use the temporary read-only memoization of the original `library_slot` helper during `script_lines`; each distinct result still comes from the original helper. Compilation, linking, SecuROM rewriting and both executable hash checks are unchanged. The function sweep and nonmatching link run independently after matching, using separate outputs, and the report waits for both. Build tools and scratch files are outside this contribution.

## Decided

Keep this as one source file's constant naming cleanup. Use bank-specific names rather than infer sound meaning from a numeric ID alone. No new compiler/game finding beyond the existing source declarations required another symptom entry.

## Next

Submit after all gates pass, then continue the already-claimed `AEAudioUtility.cpp` and `AEAudioEnvironment.cpp` helper batch on a fresh main branch. Leave tracker ticks until the PR lands.
