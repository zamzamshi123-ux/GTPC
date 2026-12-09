# A bool returned as one expression sets eax

Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.

Family: flow

**Symptom:** a `bool` function ends in `mov eax, 1 / ret` and a single `xor eax, eax / ret` that every failed test jumps
to, where yours ends in `mov al, 1 / ret` and `xor al, al / ret` (6 bytes shorter, every jump off by a few bytes).
`CTaskComplexSunbathe::CanSunbathe` (`632140`, #239), from Android's `if (hours >= 10 && hours < 18) { if (IsSunny(w)
|| IsExtraSunny(w)) return true; } return false;`. Returning only the inner `||` gives `eax` for it but keeps a separate
`xor al, al` for the hour test.

**Try:** the whole test as one returned expression, `return hours >= 10 && hours < 18 && (IsSunny(w) ||
IsExtraSunny(w));`, which matched. The out-of-line `IsExtraSunny` the function calls (`62f2d0`) has the same `eax`
returns, being one `||` expression too.
