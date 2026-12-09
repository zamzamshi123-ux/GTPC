# The first initialiser that divides by an integer global folds its value, the next one loads it

Folded into docs/decompiling.md#constants-and-data on 2026-11-15.

Family: floats

**Symptom:** a static initialiser that divides a float by a global integer compiles to `fld x; fmul [__real@1/n]` (the
global's initial value folded into a reciprocal), where the original has `push ecx; movsx eax, word ptr [g]; mov [esp],
eax; fild dword ptr [esp]; fdivr x; pop ecx`. Seen in AEVehicleAudioEntity.cpp's `AE_CRZ_MODE_VOL_INCREMENT` (`84cfc0`,
#383), `AE_PLAYER_CRZ_VOL_RANGE / AE_CRZ_MODE_FRAMES_TO_MAX_OUT` with a `static Int16` of 150. Making the global
non-`static`, or declaring it `extern` and defining it after the initialiser, still folded it.

**Try:** look for an earlier initialiser in the file that divides by the same global. In small tests with `cl` 13 at
`/O2`, of two initialisers `R / F` in one file, only the first folds `F`; the second loads it (and `(float)F` alone is never
folded). Here the original's `fmul [1/150]` just before (`84cfa0`, `AE_CRZ_MODE_FREQ_INCREMENT`) is that first division:
with both written as Android has them, `AE_PLAYER_CRZ_FREQ_RANGE / AE_CRZ_MODE_FRAMES_TO_MAX_OUT` and then the volume's,
both matched. A `/ 150.0f` written for the first had matched it alone, which hid the reason.
