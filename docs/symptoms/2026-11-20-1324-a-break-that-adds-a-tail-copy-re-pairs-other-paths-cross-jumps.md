# A `break` that adds a tail copy re-pairs other paths' cross-jumps

Family: flow

**Symptom:** you turn a case's `return` into a `break` so its jump goes to the switch end's shared tail, as crI's
switch-tail rule suggests
([11-20-1028](2026-11-20-1028-any-return-inside-a-switch-makes-the-earliest-identical-break-tail-the-kept-copy.md)),
and the jump does go there, but code elsewhere in the switch changes: another case now keeps its own copy of a tail
that the original jumps into.

**Try:** count the whole group of identical tails, not just the pair you're changing. The kept copy is chosen per
group of identical tails, so adding a `break` copy to a group changes which copy each of the others jumps to. In
`D3D9RasterClearGeneric` (4caea0, #2726; rtg, on main 6b7f34e14), the palette case's end written
`if (result) break; return FALSE;` puts the `jne` on the switch end's `return TRUE`, as wanted, but is 218 bytes off
from +166: the camera-texture path then keeps its own copy of the ColorFill/Release tail, where the original
cross-jumps it into the pool-default path's copy (`jmp 4cb01a` at 4cb40e), and the TRUE exit moves. Ours stays the
goto ([the select file](2026-11-20-1324-if-x-return-true-return-false-in-a-switch-case-is-a-select-under-cl-even-where-another-case-returns-true.md)).

For a tag explained by the same rule: `CTaskSimpleGangDriveBy::LookForTarget` (627600, #2686) keeps FIXED_RHS's
earlier `mov al, 3; jmp` copy in the original, which under cl needs a `return` somewhere in the switch, and neither
Android's text nor libGTASA's rows (8249..8321) have one; the function continues past the switch. rtg left it, as
TaskAttack.cpp was held.
