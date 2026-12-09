# An inlined callee's switch is numbered by VC6's back end, the caller's own by its front end

Family: tools

**Symptom:** an SDK object's switch looks like the caller's own text, but its `$L` case labels don't fit the function's
other numbers. In VC6 (`/Ob2`) the front end numbers a function's own case labels as it reads the file (with gaps for
what each case holds: two apart in `_rwD3D9DecompressDXT1`, `$L81401`, `81403`, ...), and every front-end number of the
file comes before the back end's first. A switch that comes from an inlined callee gets new numbers when the back end
compiles the caller: one apart, in the back end's range, with the copies of different callees in an order that follows
where the callees are defined. So rwcore.lib's d3d9dxttex.obj, whose DXT1 three-colour cases are `$L53048`-`53051`, one
apart and twenty below DecodeColorBlock's inlined copy (`53068`), had that loop in an inlined function, where our draft
had it in DXT1's own text (974 below the copy).

**Try:** compare an object's `$L` lists with ours as offsets from one label (`coff.Object` symbols, `$L<n>` with their
section). Own text and an inlined copy are told apart by where the numbers sit (below or above the jump tables' numbers,
which are the back end's) and by the step; the order of two inlined callees' definitions moves one copy's numbers
against the other's. With DXT1's three-colour loop moved into a `static __inline` helper defined ahead of
DecodeColorBlock, every `$L` of d3d9dxttex.c is the SDK object's, offset by one constant, and the copy of the texel
pointer (FAKEMATCH #2547) went: the helper walks its own parameter. Defined after DecodeColorBlock, its cases 2 and 3
came one later. In rxD3D9SubmitNode the same comparison shows the primitive count switch has the strip and the fan as
separate cases (the shared target two after the triangle list's, not one).
