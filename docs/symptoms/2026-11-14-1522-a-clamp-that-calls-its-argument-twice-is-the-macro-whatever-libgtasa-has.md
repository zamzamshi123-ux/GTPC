# A clamp that calls its argument's functions twice is the macro, whatever libGTASA has

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.

Family: calls

**Symptom:** libGTASA's DWARF has an inlined `CMaths::Min` (or `Max`) at a statement, but on PC that statement's
argument calls the same out-of-line functions twice, once for the comparison and once for the value. Written with
`CMaths::Min` (now the original's if/else) cl calls them once and the function is far off, while `MIN` matches.

**Try:** keep the macro, untagged. An inline function evaluates its argument once, so only a macro that names its
argument twice (or the expression written twice) gives two calls: PC's text there isn't mobile's. Seen in
`CAERadioTrackManager::UpdateRadioVolumes` (4ea010): the first ducking clamp,
`MIN(20.0f * CMaths::Log10(GetEffectsMasterScalingFactor() / GetMusicMasterScalingFactor()) - 9.0f, 0.0f)`, calls both
getters twice in the original (4ea1ab and 4ea1e6), where libGTASA calls them once and has `CMaths::Min` at its line 1447.
With `CMaths::Min` at that clamp only it's 109 bytes off, and 0 with `MIN`. The second clamp's code is the same either
way when inlined, but cl doesn't inline `CMaths::Min` there (`weighted=86` against `inlT=74` in the logging compiler,
`early=17`), so `MIN` is what PC had there too (202 bytes off with `CMaths::Min`; it matches under `/d2inlT90`).
