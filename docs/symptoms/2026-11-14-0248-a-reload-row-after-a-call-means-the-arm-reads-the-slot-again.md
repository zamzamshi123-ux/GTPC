# A reload row after a call means the arm reads the slot again

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: locals

**Symptom:** a loop that filters an array (`out[i] = test(in[i]) ? in[i] : NULL`) comes out with cl walking the input
with a pointer and keeping a counter in memory, where the original indexes both arrays with one register and reads
`in[i]` again after the test's call (`mov eax, [esi + ebp]` ... call ... `mov ecx, [esi + ebp]; mov [esi], ecx`).
`CTaskComplexAvoidOtherPedWhileWandering::ComputeAvoidSphere` (672080) was a draft for that with Android's
`CPed *pPed = NULL; if (...) pPed = (CPed *)ppNearbyPeds[i]; nearbyPeds[i] = pPed;` (132 bytes), after many loop
shapes.

**Try:** read the original's line table (`lines.py --cols`). 672080's loop has `pPed` loaded at 3773:24 (the column of
`ppNearbyPeds[i]` after `CPed *pPed = (CPed *)`, which r15c clang reproduces), and in the found arm a second load of
`ppNearbyPeds[i]` at 3776:28 (`nearbyPeds[i] = (CPed *)ppNearbyPeds[i];`, the column after the cast). Clang only
loads it again because the source reads the slot again after the call. Written that way, with `else nearbyPeds[i] =
NULL;`, it matches. The order of the Set and the arrays' declarations and brackets round the test change nothing.
