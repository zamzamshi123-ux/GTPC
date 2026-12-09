# Walking pointers stay apart only when stepped by hand in other blocks, or apart with a read between

Family: loops

**Symptom:** the original walks two or three pointers with the same stride where ours merges them into one (cl 13's
pairing routine, C2 10742b27, [11-15-2130](2026-11-15-2130-cl-13-latch-step-order-and-walking-pointer-merges.md)), and
nothing about the addresses' spelling (casts, `&a[i].m`, pointer locals, char or uintptr_t arithmetic) changes it.

**Try:** what the routine checks, read in C2 and checked with the ivhook kit on tiny cases and on 5dad00. Its "marker"
is the BLOCK of a candidate's step statement: pointers stepped by hand (`p = (const V *)((const char *)p + sizeof(T))`)
in different blocks of the loop body, say with an `if (...) call();` between the steps, are never merged, each keeping
its own register and its start computed ahead of the loop with an `lea` from the base. A `goto` to the next line or an
always-false `if (i & 0)` doesn't make a block that lasts that long. In one block, two hand steps are refused when they
aren't adjacent and the first pointer is read between them (`NX(a); gf = a->x; NX(b);`, 10794ebc): two pointers survive
of three. Hand-stepped pointers step with immediates (`add esi, 5Ch`) even when three are kept, so a latch with
`mov eax, 5Ch` and three `add r, eax` is three COUNTER-derived pointers sharing one stride temporary, which needs one of
the routine's other refusals (both candidates in its C824 set, or both without the +21h&10h operand flag, set by the
liveness walk at 1070995b/1070986e). Neither was ever seen: in ~40 forms of 5dad00 and the tiny cases every pair had
both 0, and a hook on the set's insertion (10747f70, `c824hook.py`) logged nothing for the whole of
PC_GrassRenderer.cpp, inner loops included. Also: a second exit from the loop (`break` or `return` in the body) keeps
the counter counting up and compared with the limit re-read from its slot (`inc; cmp eax, ecx; jl`), but the pointers
still merge. Kit: `~/.cache/gtasa-pc/helpers/dad5/` (hv.py logs the pairs per variant with ivhook installed, var.py
scores, dump.py shows the head and latch, tiny/ the test cases).
