# Two early tests joined by `||` share the later returns' epilogue; two ifs give the first its own

Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.

Family: flow

**Symptom:** the original pushes one register on entry, runs two tests that each `return FALSE`, and its first return
pops that one register (`xor eax, eax; pop ebx; add esp, 84h; ret 10h`), with the other three pushes after it. Ours
pushes all four on entry and both tests jump to the one `return FALSE` epilogue further down. Seen in `WinMain` (748710,
osw.cpp): `if (isAlreadyRunning() || RsEventHandler(rsINITIALIZE, NULL) == rsEVENTERROR) return FALSE;`.

**Try:** two ifs, `if (isAlreadyRunning()) return FALSE;` and `if (RsEventHandler(...) == rsEVENTERROR) return FALSE;`.
The first test's failure jumps to the second's `return FALSE`, which stays in place with its own epilogue, and cl sinks
the other pushes past it (docs/symptoms/2026-11-11-1048): 0x834 bytes to 0x814 here, against the original's 0x810.
