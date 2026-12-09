# EH state numbers, state stores and funclet order

Folded into docs/decompiling.md#exception-handling on 2026-11-15.

Family: classes

**Symptom:** a function with exception handling (a local with a destructor, or any `new`) differs in its
`mov [esp + N], k` state stores, in the order of its unwind funclets (`$L... is at X, the original's at Y`), or in what a
funclet reads from the frame.

**Rule** (read from cl 13's C2.DLL and checked on tiny cases in the logging compiler; the cases are in
~/.cache/gtasa-pc/ida/ehstate/kit):

- **Numbers.** C2 numbers the states in one walk over the front end's code in source order, before any optimisation
  (`107b78d1`, named `eh_number_states_walk` in that copy). Each object whose construction finishes, and each `new`
  once its memory is allocated, takes the next number from a counter that starts at 0 for each function, and its
  parent ("to state") is the state that was current then, or -1. A scope's end pops back to the parent. So numbers
  follow source order whatever the layout, a block cl throws away later still uses up its numbers, and the constructor
  of the next object runs in the state before it.
- **Stores.** The same walk puts a store of the new state right where the object's construction finishes, and a store
  of the parent state before each destructor call at the scope's end and before each `return` that leaves the scope.
  The store is a byte (`mov byte ptr`) when the old state is known and the two values differ only in their low byte
  (0 to 1, 2 to 1, 1 to 0), and a dword otherwise (always from or to -1). The store stays in the block where it was
  made: it is never sunk into the branches after it. Within that block the scheduler moves it like any other store,
  often to just before the next call. A state store followed by another one, with no call between them that could
  throw, is a dead store and is removed: a temporary built and destroyed with no call in between gets no store at all. A call to a function cl knows can't throw
  doesn't count as a call here (docs/symptoms/2026-11-08-0130-eh-states-stop-at-the-last-call-that-can-throw.md).
- **Values in registers.** A state value is an ordinary constant, so C2 can keep it in a free register when it's stored
  more than once: `or edi, 0FFFFFFFFh` before a loop and `mov [esp + N], edi` for the -1 (45f380), or `mov ebx, 4` used
  for state 4's entry store and for the `mov byte ptr [esp + N], bl` that comes back to it (6513a0). When only the
  original does this, the difference is in the register allocation (another variable holds the register in ours), not
  in the EH layout.
- **Funclet order.** Each unwind action becomes a funclet (`__unwindfunclet$<function>$<n>`) whose `$L` label numbers
  follow the state numbers, but the funclets come out in `.text$x` in the order the code that enters each state is laid
  out in the function, not in state order. A `switch` with a destructor object in cases 2, 0, 1 (written in that order)
  numbers them 0, 1, 2 and lays the code out as 2, 1, 0, so its funclets come out as states 0, 2, 1. That is why a
  switch, and not an if chain, fixed CGangWars::TellGangMembersTo's funclets
  (docs/symptoms/2026-11-09-1642-a-switch-orders-the-funclets.md). The handler (`mov eax, OFFSET FuncInfo; jmp
  ___CxxFrameHandler`) is always last.
- **Placement `new` arguments.** For `new (arg) T(...)` the funclet has to call the matching `operator delete(void *, arg)`
  if the constructor throws, so it needs `arg` again. The front end saves it in a `$T` (a frame slot, stored just before
  the `operator new` call, after the arguments are pushed) only when the argument has a call in it. A plain expression,
  such as `conv[p->b] << 8`, is worked out again inside the funclet from whatever it reads, which keeps those inputs (here
  the pointer `p`) in frame slots for the funclet instead. A named local (`int32 ref = conv[p->b] << 8; new (ref) T`)
  gives the same body code as the `$T`, and the funclet reads its slot.

**Try:** when a funclet pushes a frame slot that the body fills right before `operator new`, write the placement
argument as a local, as `DealWithNewPedPacket` (45cea0) does with `PedRef`: `PlayBackThisFrameInterpolation` (45f380)
got the original's funclets exactly that way (still a draft for other reasons). When the funclets come out in another
order, the code that enters their states is laid out in another order, so look at the branch layout (a switch against an
if chain, or the branch order) rather than at the objects. When the state numbers differ, the objects or `new`s are in
another source order, or a dead block that numbered states is missing
(docs/symptoms/2026-11-07-2230-a-dead-block-still-numbers-its-exception-states.md).

Of the 15 game drafts with EH (helpers/ehbool's fs.py on the current list), every one has the original's state numbers
and stores in the same order; only 45f380 had funclets that differed, and they now match. The state stores that differ
in 45f380 and 6513a0 are register choices (the state constant kept in a register), not EH layout.
