# Stores whose only reader is in a zero-trip loop are kept, without the reload a dead call forces

Folded into docs/decompiling.md#dead-stores-and-copies on 2026-11-15.

Family: locals

**Symptom:** the original copies values into stack locals that nothing reads, as integer moves (a vector's three
dwords), and still keeps an earlier load in a register across them (`mov esi, [ecx+4]` before the inner loop, then `mov
ecx, esi` after it). The draft drops every dead store. Passing the locals' addresses to a call that's dead (`if
(bDebug) f(&posn);`) brings the stores back, but cl then loads the pointer again after the loop. Seen in
`CWorld::TestForBuildingsOnTopOfEachOther` (563950) and `CPickups::RenderPickUpText` (455000).

**Measured:** with `while (0) printf("%p %p", &posn, &posn2);` (or `for (k = 0; k < 0; k++) ...`) after the copies,
cl keeps the stores and the register too: 563950 went from 0x2e bytes to 0x77 against 0x80, and to 0x7e with an
address-taken `uint16` index in the same loop. The index's load is hoisted out of the loop there, but its store isn't.
In 455000 the dead store comes back as a volatile gives it. So whatever read the original's locals was removed late,
after the stores had been kept. Neither draft matched this way: the slots and the layout still differ, and a
`while (0)` isn't the original's text. Treat it as a measurement, not a fix.
