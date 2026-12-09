# VC6: a found arm that jumps to the loop's top and a re-tested list end

Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-15.

Family: loops

**Symptom:** a list walk that restarts when something is found: the original re-tests `curr != end` right after the
helper's success (the walk's own exit jumps over that re-test, which VC6 threaded), the found arm sits at the end of
the function and ends in a `jmp` straight to the pass's top (`curr = first` and its test), and the pass's exit test
falls back to the same top. Android's text (`if (Find()) { ...; curr = first; } else curr = next;` inside one
`while`, all in a do-while) gives the found arm its own `curr = first` and a jump to the walk's test; with
`break` and `if (curr != end) {found} else {update}` inside the do-while, VC6 sends the found arm through the
do-while's test (it doesn't thread `curr != end` there).

**Try:** an endless loop: `for (;;) { curr = first; while (curr != end) { ...; if (Find()) break; curr = next; }
if (curr == end) { update...; if (exit test) break; } else { found... } }`, the update arm first (it's laid out
first). 75b780 RpTriStripMeshTunnel matched with it (69 instructions off the SDK object to 0), together with stepping
`tunnel->maxLength++` ahead of `numTunnels = 0` (the other order holds the stepped value in eax and copies it to ecx
for the exit test). Under VC6, PlaneSectorStreamRead's layout did NOT respond to any goto arrangement (18 forms, two
results), so this lever is the loop shape, not the jump targets.
