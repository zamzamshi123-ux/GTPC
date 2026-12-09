# cl 13 gives back a callee-saved register whose constants are worth two or less

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** the colour log has a `node` and a `pick` for a constant's `tv0` (`pick id=2 ebx=0 ebp=0 -> ebx`), but the
code has the constant as an immediate at every use, no `mov ebx, k` and no `push ebx`. Or the other way round: the
original keeps a constant in esi, edi, ebx or ebp for only two or three uses, where ours has immediates.

**What cl 13 does** (read from C2.DLL, notes in ida/constreg/NOTES.md): after the colouring, the pass that hands out
scratch registers (1075a204) also scores each callee-saved register. esi, edi, ebx and ebp start at 0 (eax, ecx and
edx never take part). Walking the code, each use of a constant through the register adds the same cost the colourer
uses for a constant's use (1 when the constant's other operand is in memory, `cmp [esi+4], ebx` or `mov [m], bx`, and
0 against a register, in a push or in a compare with 0), times the block's loop factor; each load of a constant into
it (`mov ebx, 5`) takes 1 times the loop factor off. Any other reference to the register, a variable, a scratch
temporary or a call's clobber, makes it a register that is never given back. At the end of the function
(1075dda3), each register whose score is 2 or less is given back: every load of a constant into it is deleted and
every use becomes the constant itself. So:

- a constant in a callee-saved register of its own keeps it only with a weight of 3 or more, where weight is the log's
  `weight` (memory-operand uses less one for the load);
- the score is per register, not per range: two constants, or two pieces of one, that share a register add up (a 2
  and a 1 in ebx one after the other keep it at 3);
- a constant in a callee-saved register that also holds a variable somewhere else in the function is never given back,
  whatever its weight;
- a constant in eax, ecx or edx is never given back (a leaf function's constant with weight 1 stays in edx).

The checks behind it, with a logging hook that prints each register's score (ida/constreg/kit/relhook.py):

| case | constant's weight (log) | predicted score | logged score | code |
|---|---|---|---|---|
| t3a: 5 against two members across calls | 1 | 1 | 1 | immediates |
| t3b: three members | 2 | 2 | 2 | immediates |
| t3c: four members | 3 | 3 | 3 | `mov ebx, 5` kept |
| t3d: five members | 4 | 4 | 4 | kept |
| t4b: 7 (weight 2) then 5 (weight 1), both ebx | 2 + 1 | 3 | 3 | both kept |
| t4c: 5 alone (weight 1) | 1 | 1 | 1 | immediates |
| t4d: 5 in a loop, in ebp | 1 | 1 | 1 | immediates |
| t5a, t5b: leaf, 5 in edx (weights 2, 1) | - | never | - | kept |

**Try:** when a constant the original keeps in a callee-saved register comes out as immediates though the log gives
it the register, count its memory-operand uses in the original: it needs three more than its loads in that register
(a load in a loop counts double), or a variable sharing the register. When the original has immediates where ours
keeps a constant in a register of its own, ours has one memory-operand use too many there. A probe of one more store
of the constant to a global (`gProbe = 5;`) in the range says which side of the line it is on.
