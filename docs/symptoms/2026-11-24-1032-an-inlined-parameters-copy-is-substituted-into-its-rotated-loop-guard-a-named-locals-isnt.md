# An inlined parameter's copy is substituted into its rotated loop's guard, a named local's isn't

Family: locals

**Symptom:** a loop over a pointer started from a global (`p = G; while (p->parent != p) p = p->parent;`) reads its
first test through the global's register in the original (`mov ebx, G; mov ecx, [ebx]; cmp ecx, ebx; mov ebp, ebx`),
and through the loop variable's after the copy in the draft (`mov ebp, ebx; mov ecx, [ebp]; cmp ecx, ebp`). Or the
loop itself is right, written with a `parent` local, but a register elsewhere in the function is wrong because the
global's range has a lower colour priority than the original's. On cl 13, rwD3D9RasterCopyQuad (4caae0): the global's
range is weight 8, prio 33 with an inlined helper walking its parameter, weight 4, prio 23 with any written-out walk,
so it takes ebx at the end of colouring round 2 instead of near its start, and the cube/face byte (32) gets ecx ahead
of srcTopRaster's piece, which is moved to edx with a `mov edx, ecx` (cp6, #2892).

**Try:** the helper's parameter is a `$T` set from the global; once the loop is rotated, that copy is substituted into
the guard, so the guard's two references count for the global's range while the `$T` keeps its weight (30). A named
loop variable's copy isn't substituted, and writing the guard on the global by hand moves those references off the
loop variable (weight 26, prio 28, dropped in round 1). Two probe stores of the global in the walk's entry block give
the range weight 8 and the original's registers elsewhere, so this is the number to move. Rounds: a round ends at the
pick that takes the last free register of a range still in the list, so read `dropped` lines as round ends. cl 13 writes
out a C helper under every inline keyword (`static`, `__inline`, `__forceinline`, `extern __inline`), so the helper
can't stay if the original has no copy of it.
