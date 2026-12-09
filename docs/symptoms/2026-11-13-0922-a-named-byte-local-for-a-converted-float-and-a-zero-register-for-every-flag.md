# A zero register compared with every flag is a named byte local taking the place of a conversion cl shares itself

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** cl keeps 0 in ebx for the whole function and tests every byte flag with `cmp byte ptr [x], bl`; the original
zeroes ebx for one case, ebp further down, tests flags with `mov al, [x]; test al, al`, pushes a fourth register and is
longer. `CHud::DrawHelpText` (58b6e0): 0x20 bytes short, with `xor ebx, ebx; cmp al, bl` at its top.

**Try:** look for a value the original zero-extends once into ebx (`xor ebx, ebx; mov bl, al` after `__ftol2`, then
`push ebx` at each use) and see whether the draft names it. Here it was `alpha = (uint8)fAlpha`, passed to CRGBA and to
four `GetRGB` calls. Named, its range had four registers free, and the zero's range, held to ebx by the byte compares,
kept it off ebx (`ebx=600` in its pick). With `fAlpha` passed at each call and no local, cl shares the conversion in a
temporary that is a byte across calls, so its `node` line has `free: ebx` alone, and with `prio=89` it's coloured first.
The zero then shows as two ranges in the log (ebx inside the one case, ebp after the first switch) and the flags are
loaded and tested, as in the original. Also there: `x * 0.001f * 200.0f` folds to one multiply by 0.2f, and the original
multiplies twice, which is `200.0f * (x * 0.001f)`, the form `DrawFadeState` has.

It's still a draft, 3 bytes off: see 2026-11-13-0922-the-scheduler-issues-two-nodes-a-cycle.
