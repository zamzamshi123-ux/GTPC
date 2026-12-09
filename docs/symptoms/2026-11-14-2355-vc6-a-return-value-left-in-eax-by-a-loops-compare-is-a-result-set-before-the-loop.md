# VC6: a result left in eax by a loop's compare is a result variable set before the loop

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** a RenderWare draft one instruction long: after its last loop it reloads the value it returns
(`mov eax, [esp+80h]`, the `maxcols` argument), where the original returns straight after the loop, as the loop's
`cmp edi, eax` already had that value in `eax`. Or the original keeps a count in a slot and also in a callee-saved
register (`mov edi, [esp+10h]; cmp edi, edx`), returning one or the other on different paths, where the draft has
only the slot.

**Try:** one return of a result variable, assigned where the value is first known. `RwPalQuantResolvePalette` (80af60)
matched with `numcols = CountLeafs(...); if (numcols <= maxcols) { ExtractNodes(...); } else { ...; numcols =
maxcols; for (i = 0; i < maxcols; i++) {...} } return numcols;`: with `numcols = maxcols;` after the loop the reload
stayed (404 instructions against 403), and returning from each arm was 10 lines off. The inlined `CountLeafs` had to
have one return too (`n = 1;` for a leaf, `return n;` at the end; it matches as its own function either way), so that
its count is the variable `numcols` copies; Android's three returns were 23 lines off.
