# Locals Android's text dropped are in the original's DWARF, and they count

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: locals

**Symptom:** a function only matches with a count workaround (casts, brackets or unused `int nUnusedN = 0;` locals
that move C2's symbol numbers), and Android's text gives nothing more to declare. But the original's DWARF
(`../gtasa-android/tools/locals.py lib/armeabi-v7a/libGTASA.so <mangled>`) lists locals that neither Android's text
nor ours has, usually with no location or a `const_value`: unused locals, or locals of code compiled away. It also
lists the locals of every INLINED copy of a helper, which shows when the original's helper had a named result that
ours returns directly.

**Try:** declare them where the DWARF puts them, each with a value: each such local counts as a symbol, and in a helper
it counts once per inlined copy. `CVehicle::ProcessBoatControl` (6dbce0) matches without its four `(float)fabs` (#2189)
once it has the thrust block's `CVector vecWaterJet`, `bool8 bSpecialCameraMode` (const 1), `CVector posWake` and
`CVector speedWake`. With all four, the vectors need initialisers that are copies or sums (a Multiply3x3 call stays
in the code, 4039 bytes), and the vectors declared bare are 4 bytes off. Some subsets match too (posWake and speedWake
declared bare, nothing else), as the count works modulo a window; the full DWARF set is the form kept. `CTimeCycle::CalcColoursForPoint` (5603d0) matches Android's text at
the sky bottom red (#2132, no `BottomRed` local) once the inlined `InterpColorInt` / `InterpColorFloat` /
`InterpValInt` have Android's `float color` / `float f` results, and any one of the three is enough. Not every DWARF
local moves something. Function-level `static`s (6f86a0's DerailSpeed/BendyLimit) don't count. A float that's only
copied (`Distance` in CAESound::CalculateVolume) or an unused initialised float (`fSuspensionDistSqr` in
ProcessColModels) doesn't move C2's `tv` temporaries (locals move them only in steps of 32, V1). The whole list is in
`/home/owner/.cache/gtasa-pc/nearmiss/dwarf-const.txt` (helpers/dconst/scan.py, inl.py for inlined helpers).
