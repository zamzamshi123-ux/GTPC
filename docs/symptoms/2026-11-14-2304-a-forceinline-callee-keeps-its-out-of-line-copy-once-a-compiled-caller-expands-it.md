# A __forceinline callee keeps its out-of-line copy once a compiled caller expands it

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.

Family: calls

**Symptom:** the original inlines a big function (one cl 13 turns down before scoring, `early=-1`, as for
`CPopulation::PlaceCouple`'s `cost78=1190` in `AddToPopulation`) and still has an out-of-line copy of it that nothing
calls. `__forceinline` gets the inlining, but in the matching build the copy then disappears, which reads as if the
original couldn't have used `__forceinline`.

**Try:** it can. A member function defined in the .cpp with `__forceinline` is still emitted out of line when a caller
in the same object expands it (scratch file: `f` expanded into `g`, `?f@A@@SAXH@Z` still defined, with no call to it;
`g` needs EH of its own for `f`'s `new` to be expanded). The copy only goes when no compiled function calls it, as in
the matching build while that caller is still a draft. So put the keyword in once the caller matches, or under
`#ifdef NONMATCHING` while it's a draft. `AddToPopulation` (614720) and `PlaceCouple` (613d60) match together that way.
