# SecuROM's re-encoding is a deterministic reassembly; its sequences and the base's collapse of them aren't

Folded into docs/decompiling.md#where-the-rewritten-forms-come-from on 2026-11-15.

Family: tools

**Symptom:** a rewritten function's cl output (`dual` or `equivalent`) differs from the compact exe only in encodings,
and you want to know whether cl's bytes can be turned into the protected ones by rule. Measured on 2026-11-14 over the
203 pairs (193 dual, 10 equivalent; 192 moved, 11 patched), with cl's linked bytes from `build/gta_sa.exe` (and, for
the 10 equivalent ones, cl's object with its relocated fields filled from the compact), and checked against the 957
rewritten functions that match byte for byte (296 moved, 661 patched), where the compact's bytes are cl's.

| Rule (SecuROM's reassembler) | Rewritten in moved and patched pairs | Left as cl's in matching rewritten functions | cl emits it elsewhere (untouched code) |
|---|---|---|---|
| `[base + index]` with scale 1: base and index swapped (`8d 04 11` -> `8d 04 0a`), either register order | 202 of 202 | none there | 7,025 |
| A swapped base that's `ebp` takes a `disp8` of 0 (`8d 0c 2f` -> `8d 4c 3d 00`); a zero `disp8` on a base other than `ebp` is dropped (`8b 54 24 00` -> `8b 14 24`, cl's padding `8d 9b 00 00 00 00` / `8d a4 24 00 00 00 00` / `8d 64 24 00` / `8d 49 00` -> `8d 1b` / `8d 24 24` / `8d 24 24` / `8d 09`) | 16 of 16 `[esp + 0]`, 68 of 68 padding `lea`s; 19 `[ebp + 0]` kept, and `mov edi, edi` (15) | none there | 1,825 `[esp + 0]` |
| `cmp r8, r8` is `38 /r`, not cl's `3a /r` (`3a d3` -> `38 da`). Only `cmp`: `02`, `03`, `0b`, `1a`, `1b`, `23`, `2b`, `32`, `33`, `3b`, `8a`, `8b` keep cl's form (1,037 of 1,037) | 21 of 21 | none there | 382 |
| `test r1, r2` has its ModRM fields swapped (`85 c7` -> `85 f8`) | 1 of 1 (444530) | none there | 243 |
| A 16-bit immediate that fits in a signed byte is `66 83 /x ib` (`66 3d 01 00` -> `66 83 f8 01`, `66 81 3e ff ff` -> `66 83 3e ff`, `66 0d ff ff` -> `66 83 c8 ff`) | 24 of 24 | none there | 662 |
| The bytes a `jmp` skips (cl's `eb 03` over `8d 49 00`) are nops: `eb 03 90 90 90` | 11 of 11 in moved functions copied verbatim | - | - |
| Relative branches laid out again: short where the displacement fits, near otherwise | 1 cl near -> short (449100); 1,234 others as cl's | all | - |
| Patched instructions: the crack's `jmp` to SecuROM's stub ends where the instruction did, and our base's maker put the stub's instruction back over it: padding as nops, an instruction shorter than the `jmp` at its start, a longer one ending where the `jmp` ends | 11 of 11 | 661 | - |

These hold for every eligible instruction: no instruction a rule covers is left in cl's form in a rewritten function
(the 957 matching ones are matching because none of their rewritten bytes holds one), and SecuROM's output never has
these cl forms. There's nothing to predict.

What no rule gives is SecuROM's inline sequences, and how our base's maker collapsed them. In the `.HOODLUM` copy,
a few instructions are replaced by `pushfd; mov eax, K1; push esp; xor eax, K2; push <helper>; call eax; ...;
popfd` (a constant computed at run time), or by a `call` to a stub that computes its target from bytes of the game's
own code. That's about 5% of the candidates (a `push imm` in 33 of 571, a `call rel32` in 44 of 833, a `mov reg, imm`
in 13 of 424, an absolute memory operand in 18 of 919, roughly counted), from 0 to 11 in a function, and neither the
candidate's position in its function nor its kind says which. Where a function had one, the maker re-assembled the whole
function: the long `push` of a small value is a collapsed sequence (13 of the 15 in the pairs sit at one), all 11 cl
short branches that are near in the compact span a sequence (SecuROM's layout needed near, and the maker kept that size),
and it dropped 4 of the 6 single `nop`s and 3 of the 5 `eb 03` pads there (one more became `eb 00`), all of which
SecuROM's copy still has. None of that shows in cl's bytes.

Other facts: all 500 moved functions are between 401000 and 49d310 (2,448 functions; 20% moved, mostly 64 to 255 bytes,
more adjacent pairs than chance), as if SecuROM took 500 from the start of `.text`. Each body in `.HOODLUM` starts at the
same address mod 16 as its slot (500 of 500; mod 32 only 266), 390 of 499 follow the previous one at exactly its slot's
size, and they aren't in address order. SecuROM put its stubs in the slots it vacated: the patched instructions' 708
`jmp`s all go into one, and what our base has after a moved function's `ret` is those stubs' bytes.

**Try:** a prototype `rewrite(cl_bytes, address)` with the rules above reproduces the compact's code byte for byte for
164 of the 192 moved pairs (all 144 that our base copied from `.HOODLUM` as SecuROM left them, and 20 of 48 it
re-assembled). 99 of those are the whole slot, padded with nops; the other 65 need the cracked exe's bytes after the
`ret`. It also gets 11 of 11 patched pairs. It changes none of the 957 matching functions. The 28 it misses are all
functions with sequences: 10 near branches, 10 long pushes, 5 dropped nops or pads, the folded `cmp` in 470510, and the
`shr ebp, 0` in 49af10. It does nothing for the 27 drafts in rewritten functions: what they get wrong is the source, not
the encoding. So SecuROM's re-encoding can be reproduced, but its sequences can't be from cl's bytes; the cracked exe
shows where they are. Journal: 2026-11-14-2207-sr1.
