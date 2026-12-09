# 2026-11-18: codex2 door and global-weapon audio names

## Done

Continued #3108 on fresh branch `codex2-3108-door-global-audio-names` from upstream main `67724cd77`, after submitting the previous effects batch. The door/global files were claimed before the evidence audit and edits.

In `AEDoorAudioEntity.cpp`, named the door bank and slot, the loop/open/limit sound IDs, and garage-door/entry-exit events throughout the dispatch and timeout code. In `AEGlobalWeaponAudioEntity.cpp`, named the weapon/vehicle bank and slot checks and the rocket-launch/thrust sounds in `ProjectileFire`; the old numeric-to-name comment is now expressed by the code itself.

Every replacement uses an existing `Audio/PC` enum. Compared both permitted Android source files and checked their names and values in libGTASA's DWARF. The door bank is 51 in slot 31, with loop/open/limit sounds 0/1/2 and public events 159 through 163. Rocket launch uses bank 143, slot 5, sound 68; thrust uses bank 138, slot 19, sound 26. No new compiler/game finding beyond these existing source declarations required another symptom entry.

## Validation

All 26 recorded functions matched in targeted checks (7 door, 19 global weapon), including their references and exception funclets. All four repository gates passed:

- Full matching build: `matches`; both compact and patched executable hashes exact, including all 204 source functions passed through SecuROM rewriting.
- `try-func.py --all`: `0 failed`. The VC10 sides of 195 dual functions were skipped because `deps/vc10` is absent; their compact-side comparisons passed.
- Full nonmatching build: linked `build/gta_sa_nonmatching.exe` successfully.
- `report.py --summary`: succeeded and wrote `build/report.json`.

`git diff --check` also passed.

Builds use the temporary read-only memoization of the original `library_slot` helper during `script_lines`, as in the preceding codex2 batches. Compiler flags, object contents, linking, SecuROM rewriting and both executable hash checks are unchanged. After the matching build completes, `--all` and the nonmatching link run independently: comparisons use the finished original executable/map and their own process output folders, while the nonmatching build writes its separate executable/map. The report waits for both.

## Decided

Keep this as a two-file naming diff with no new workaround or shared-header edit. Private state IDs, environment masks, delays, frequencies and other unnamed constants retain their original forms.

## Next

Submit after all gates pass, then continue the already-claimed `AudioEngine.cpp` / `AEFrontendAudioEntity.cpp` public-event and bank naming batch on a fresh branch. Leave tracker ticks until the maintainer lands the PRs.
