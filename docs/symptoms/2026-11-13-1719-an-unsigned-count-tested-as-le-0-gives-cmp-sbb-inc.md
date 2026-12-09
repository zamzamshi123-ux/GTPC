# An unsigned count tested as `<= 0` gives `cmp 0, n; sbb al, al; inc al`

Folded into docs/decompiling.md#where-the-rewritten-forms-come-from on 2026-11-14.

Family: flow

**Symptom:** a bool function ends `xor ecx, ecx; cmp ecx, edx; sbb al, al; inc al` on an unsigned counter, where ours,
written `if (n == 0) return TRUE; return FALSE;` as Android has it, ends `test eax, eax; sete al`. It looks like a
SecuROM rewrite next to real ones (`CScriptResourceManager::RemoveFromResourceManager`, 470510, a moved function), but
the cracked exe's .HOODLUM copy has the same bytes, and it's cl's code.

**Try:** `n <= 0` (or `n > 0` with the returns the other way round, or `return n <= 0;`). cl 13 doesn't turn an unsigned
`<= 0` into `== 0`: it compares 0 with n and makes the bool from the carry. `n < 1`, `!n` and `== 0` all give `sete`.
With it, 470510 is the original byte for byte but for SecuROM's `push eax; mov eax, -1; cmp esi, eax; lea ecx, [ecx];
pop eax` for `cmp esi, -1`, which `--equivalent` doesn't take yet.
