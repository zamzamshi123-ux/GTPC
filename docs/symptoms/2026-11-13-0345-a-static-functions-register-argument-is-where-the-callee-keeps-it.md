# A static function's register argument is where the callee keeps it, and its caller's registers follow

Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.

Family: calls

**Symptom:** a `static` function with one caller takes its argument in a register (cl 13 does that for a file's own
functions at `/O2`). The original has it in a callee-saved register that the function never saves (`push esi` as a call's
argument with only `edi` pushed in the prologue), ours in `eax`, with the same statements in another order round the
first call. Its caller is hundreds of bytes off in nothing but register names: the variable it passes, and through it
every other callee-saved value of the function, is in another register, with a `mov eax, reg` ahead of the call that
the original doesn't have. Seen in `InitApplication` (7486a0) and `WinMain` (748710), osw.cpp: `InitApplication` 37
bytes off, `WinMain` with instance, argc, the loop counters, the constant 1 and `SystemParametersInfoA`'s address all
rotated (`ebp/edi/esi/ebp/edi` for the original's `esi/ebp/edi/edi/ebp`).

**Seen:** the callee decides, not the caller. With `windowClass.hInstance = instance;` ahead of
`windowClass.hIcon = LoadIconA(instance, ...)`, as the RenderWare skeleton has them, the instance's last use is the
store, which cl puts ahead of the call, so the argument dies before it and arrives in `eax`. The original calls
`LoadIconA` before any member is stored and stores `hIcon` in its place after `hInstance`, so the instance is live
across the call and has to be in a callee-saved register: `esi`, and the argument arrives there. With
`HICON icon = LoadIconA(instance, MAKEINTRESOURCEA(100));` ahead of the stores, `InitApplication` matched, and
`WinMain`, unchanged, went from 93 differing bytes to 16.
`windowClass.hIcon = LoadIconA(...)` as the first statement gives the register too, but stores `hIcon` first.

**Try:** when a static function's caller is off by a rotation of its callee-saved registers, look at the callee first:
which register its argument arrives in, and whether the original keeps the argument across a call where ours lets it
die. The order of the callee's calls and stores in the asm says where the value has to be worked out.
