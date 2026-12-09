# cl 13 keeps a store nothing reads only for an escaped local, or when the reader is folded away late

Folded into docs/decompiling.md#dead-stores-and-copies on 2026-11-15.

Family: locals

**Symptom:** the original stores a value to the stack and never reads it (`mov [esp+N], reg`, or for a 16-bit value
`xor r, r; mov r16, [m]; mov [esp+N], r`), where the draft has no store at all.
Seen in 563950, 68dc60, 455000 and 604500.

**Try:** read C2.DLL (cl 13.00.9466's back end; names and addresses in `ida/dse/NOTES.md` of the IDA kit). The order is:
the inliner, constant-condition folding, the flow graph, then the global optimiser (escape prescan, CSE, hoisting, dead
stores), loops, lowering and if-conversion, the register allocator, the jump optimiser. Every store to a local that
nothing reads is deleted in the global optimiser. Only two things bring one through, and they leave different marks:

1. The local ESCAPES. At the start of the global optimiser a prescan walks every tuple still in the function and marks
   each symbol whose address appears in one. Constant conditions are folded just before it, but their dead blocks stay
   in the tuple list, so an address taken only inside `if (0)`, `while (0)` or a zero-trip `for` still counts (patching
   the mark out of the prescan deletes those stores again). An address stored only into a local nothing reads does not
   count, and neither does one inside an INLINED callee's constant-false branch (the inliner folds that first). For an
   escaped local a store survives exactly when some path from it reaches, before the local is overwritten, a call, a
   read through a pointer that was loaded from memory or a global, or a direct read. Function exit, a direct global
   read, a write through a pointer, and a read through a PARAMETER pointer don't keep it. The marks of this kind: the
   store is never hoisted out of a loop (the load can be, the store stays in the loop), a store right before the return
   is always deleted, and each escaped variable gets a slot of its own for its scope (two vectors in nested loops take
   two slots). A `uint16` local stored this way gives exactly the `xor; mov r16; mov dword` form (an int gets `movzx`),
   and it may sit in a dead argument slot.
2. The reader is in a block that a LOCAL constant flag kills (`bool bDebug = false;` ... `if (bDebug) ...`). That
   condition is only folded after dead-store elimination, CSE and hoisting have run, so whatever values were live into
   the block are still computed, and with no reads left they get a memory home with no lifetime: they land in any free
   slot, a dead argument's included, invariants are stored once in the loop's preheader, and a call in the dead block
   doesn't force reloads after it. But cl forwards member copies to their source first, so it's the base pointers
   (pEntity, pEntity2) that get stored, not the copied vectors.

So a dead store in its own slot, inside its loop, with a call or pointer read after it, comes from an escaped local. A
dead store sharing another variable's slot, hoisted to a preheader, or directly before the return can't: it comes from
`volatile` or a reader removed this late. 563950's index (preheader, the `list` slot), 68dc60's model index (before the
return, pPed's slot), 455000's WeaponType (the scale conversion's slot) and 604500's `&m_vecMoveSpeed` (cornerAngle's
slot) are all of the second kind. No natural reader that matches their exact values was found. Readers removed after the
register allocator (an `||` test or identical arms merged by the jump optimiser) leave a register load, never a store.
