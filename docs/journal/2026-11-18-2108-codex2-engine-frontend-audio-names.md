# 2026-11-18: codex2 engine and frontend audio names

## Done

Continued #3108 on fresh branch `codex2-3108-engine-frontend-names` from upstream main `081f51572`. Both files were claimed before the evidence audit and scratch preparation.

In `AudioEngine.cpp`, named the public frontend events reported during service, radio reset/retune and loading-tune changes, plus the entry/exit door event. Replaced all twelve bank/slot pairs in `InitialisePostLoading` with existing PC enum names, preserving their conjunction and evaluation order. In `AEFrontendAudioEntity.cpp`, named the scanner reset/loading-tune checks and six public event cases in `UpdateParameters`.

Compared both permitted Android source files and checked event/bank/slot values in libGTASA's DWARF. These are existing source declarations rather than a new compiler/game finding, so no additional symptom entry is needed.

## Validation

All 114 recorded functions passed targeted comparisons (107 engine, 7 frontend), including references and exception funclets. All four repository gates passed:

- Full matching build: `matches`; both compact and patched executable hashes exact, including all 204 source functions passed through SecuROM rewriting.
- `try-func.py --all`: `0 failed`. The VC10 sides of 195 dual functions were skipped because `deps/vc10` is absent; their compact-side comparisons passed.
- Full nonmatching build: linked `build/gta_sa_nonmatching.exe` successfully.
- `report.py --summary`: succeeded and wrote `build/report.json`.

`git diff --check` also passed.

The temporary full-build runner memoizes only the original `library_slot` helper's read-only results during `script_lines`, with every distinct answer still computed by the original helper. Compilation, linking, SecuROM rewriting and executable hash checks are unchanged. After matching succeeds, the function sweep and nonmatching link run independently using separate outputs; the report waits for both. No build tools or scratch files are part of this contribution.

## Decided

Use existing public enum names without changing declarations in shared headers or introducing a workaround. Track-time sentinels, delays and the existing unconfirmed environment-bit names retain their current forms.

## Next

Submit after all gates pass, then continue the already-claimed single-file weapon-audio naming batch on a fresh main branch. Keep tracker ticks for landed PRs.
