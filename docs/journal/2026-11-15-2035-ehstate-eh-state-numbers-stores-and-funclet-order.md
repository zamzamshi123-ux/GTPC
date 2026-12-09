# 2026-11-15: how cl 13 lays out exception-handling state (ehstate)

**Question.** How does cl 13 number EH states, where does it put the `mov [esp + N], state` stores, in what order do the
unwind funclets come out, and how do EH and temporaries interact? Then apply it to the EH drafts.

**Read in C2.DLL** (an IDA copy at ~/.cache/gtasa-pc/ida/ehstate; names given there): the EH module sits at
107b3ea5-107b8477. `eh_number_states_walk` (107b78d1), called from the function setup (107686ba) before the optimiser,
walks the front end's tuples in order; at each "unwind begin" it takes the next number from a per-function counter
(`eh_state_push_number`, 107b4f1e, reset by `eh_function_init`, 107b7da4) with the current state as its parent, and
`eh_emit_state_store` (107b7c0c) makes the store, as a byte when the old state is known and the two differ only in the
low byte. `eh_make_unwind_funclet` (107b4c38) turns each unwind action into a funclet block named
`__unwindfunclet$<f>$<n>`. Hex-Rays through the MCP bridge was unreachable, so decompiling was done through
execute_python on that copy, as the brief allows.

**Checked on tiny cases** (logging compiler, /O2 /GX /J; kit/t1-t4.cpp): numbers in source order across scopes (two
objects in two blocks get 0 and 1); byte stores 0->1->0 and dword -1->0 and 0->-1; a temporary built and destroyed with
no call between gets no store; a store made after a construction stays in its block and isn't sunk into the branches
after it; the -1 kept in a register in a loop (`mov [EHRec], edi`); a switch with objects in cases written 2, 0, 1
numbers them 0, 1, 2, lays them out 2, 1, 0 and emits the funclets as states 0, 2, 1 (layout order); a placement
`new`'s argument is saved in a `$T` for the funclet only when it has a call in it (`h() << 8`), while a plain expression
(`conv[p->b] << 8`) is worked out again in the funclet, and a named local gives the `$T`'s body code.

**Applied.** fs.py on the current draft list gives 15 game drafts with EH. Every one has the original's state numbers
and stores in the original's order, and all but 45f380 have the original's funclets. 45f380
(PlayBackThisFrameInterpolation) recomputed each placement new's pool handle in its funclets from a saved packet
pointer; with the handle in a local (`VehicleRef`, as DealWithNewPedPacket's `PedRef`) its funclets are now the
original's and the body went from 123 differing hunks to 82. It stays a draft for ScaleAll's inlining and the -1 kept
in edi (a register choice: Interpolation holds edi in ours). 6513a0 keeps state 4 in ebx in the original, also a register
choice. 604500, 63e990 and 68dc60 differ for reasons that aren't EH (frame, layout, rotation).

Symptom: docs/symptoms/2026-11-15-2035-eh-state-numbers-stores-and-funclet-order.md.
