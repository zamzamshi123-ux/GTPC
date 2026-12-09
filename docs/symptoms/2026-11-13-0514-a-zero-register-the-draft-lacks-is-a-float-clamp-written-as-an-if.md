# A zero register the draft lacks is a float clamp written as an `if`

Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.

Family: locals

**Symptom:** the original keeps 0 in a callee-saved register for the whole function (`xor ebp, ebp` near the top, then
`push ebp` for every `false` and `NULL` argument, `cmp reg, ebp` for every NULL test, `mov [esp+1Ch], ebp` for a
counter's start) and saves one more register than ours, which uses `push 0` and `test reg, reg` everywhere, so every
stack offset differs too. Initialising the counter where it's declared and adding valued locals change nothing.
`CCarCtrl::CreateConvoy` (42c740): 908 bytes.

**Try:** look for a store of the zero register into a float (`mov [esi+3C8h], ebp` after `fcomp 0.0f; fnstsw ax; test ah,
5; jp`): a clamp written `if (x < 0.0f) x = 0.0f;`, where the draft has Android's `x = MAX(x, 0.0f);`. The macro
compiles to `fcom; fst; test ah, 41h; je; fstp st(0); fld 0.0f; fstp`, which never stores an integer zero. The `if`
stores one, inside the function's loop, and with it the zero is in ebp everywhere (the constants log already had the
constant 0 at `refs=30` with the macro, and the allocator's log a `tv0` picked for ebp that no code used, so neither
log shows the difference by itself). 496 bytes are left, which went with the `if`/`else`
of the collision test turned round so that the long arm comes first, as the original lays it out (FAKEMATCH #2135 for
both). So for a missing zero register, read every store of that register in the original, not only the pushes and
compares: the one that isn't an integer in the source is the statement to rewrite.
