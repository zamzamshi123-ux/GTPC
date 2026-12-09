# A compare with zero uses the zero register only when it tests a variable

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** the original compares a call's result with a register that holds 0 (`xor edi, edi` / `cmp eax, edi`),
where the draft tests it (`test eax, eax`) and clears the register after the jump; everything else is the same. C2 (cl 13
and VC6 alike; VC6's `1072e863` in its `C2.DLL`) gives a constant a temporary of its own only at the operands it admits,
and a compare with 0 is admitted only when its other operand is a variable. A call's result tested straight away isn't
one, and neither is a local assigned once and tested once, as C2 folds it into the call's result first. A local that is
used again after the test, or that two assignments reach, stays a variable, so the 0 becomes a reference of the zero's
temporary, whose range then starts there and whose register the compare uses. The logging compiler's `constant ... key=0`
line counts it: `if (f() < 0)` and `hr = f(); if (hr < 0)` give the same `refs`, `hr` used again later or assigned twice
gives one more (both compilers alike). `mov x, 0` into something that isn't a variable isn't admitted either.

**Try:** hold the result in a local that a second assignment reaches before the test. `RwD3D9ChangeVideoMode` (7f8640)
matched with `hr = IDirect3DDevice9_Reset(...); if (SUCCEEDED(hr)) { if (!D3D9RestoreVideoMemory()) {
D3D9DeviceReleaseVideoMemory(); hr = E_FAIL; } } if (FAILED(hr)) { ... }`: VC6 jump-threads the failed restore straight
to the old-mode path, so the code is the result flag's, but the first test is `cmp eax, edi` against the zero the
inlined light loop keeps in edi. A result flag, an `hr` tested once, `>= D3D_OK` and every statement order had given
`test eax, eax` (13 bytes). Other RenderWare drafts with such a hunk against their SDK objects: 80e270, 7c9680, 761170,
81f360, 7f5b10, 754e20 and 759790.
