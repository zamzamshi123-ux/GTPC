# A reference with no code moves a local's symbol number, and so its reload order

Folded into docs/decompiling.md#spilled-and-dropped-ranges on 2026-11-15.

Family: locals

**Symptom:** under VC6, two reloads at a loop exit or a join come out in the wrong order, with equal priority in a
scheduler region of their own (#2606: they follow the split ranges' numbers).

**Try:** the old range numbers come from the freed constant temporaries, popped by tracked variables in symbol-number
order, and VC6's front end numbers a local at its FIRST REFERENCE. A statement with no code, `(void)height;` (or
`height;`, or `if (0) height = 0;`), ahead of the other locals' first uses gives the variable an early number and a low
range number, so its reload comes first. _rwD3D9ImageFindFormat (7ffff0) matched that way, with height read in the
palette arm and passed to the inlined helper so the helper used the outer variable (FAKEMATCH #2667). File-scope
declarations move the numbers of everything after them the same way (749f70, 12 unused externs, FAKEMATCH #2663).
