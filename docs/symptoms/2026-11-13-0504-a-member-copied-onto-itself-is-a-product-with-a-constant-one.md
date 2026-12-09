# A member copied onto itself in memory is a product with a constant 1.0f

Folded into docs/decompiling.md#androids-unused-declarations on 2026-11-14.

Family: order

**Symptom:** the original loads members of a local object and stores each back where it came from, with nothing in
between: `mov ax, [esp+8eh]` ... `mov [esp+8eh], ax` for six `uint16`s, `mov edx, [esp+68h]` ... `mov [esp+68h], edx`
for six floats (moved as integers), interleaved by the scheduler. Written out as copies, cl drops them whatever the
form (direct, through locals, inline functions, pointers, a struct copy), and the function is a few dozen instructions
short. `CTimeCycle::CalcColoursForPoint` (5603d0), after the underwater colours' `Interpolate`: 3057 bytes off, most of
them only the shift.

**Try:** look in Android's text for a constant it declares and never uses, here `const float DarknessMult = 1.0f;` in
that block, and multiply the members by it: `UnderWater.m_nSkyTopRed *= DarknessMult;` and so on for the six sky
colours, then the six ambient ones. cl folds `x * 1.0f` to `x` and the conversion back with it, but keeps the
assignment to a member of an object whose address is taken, so each one is a load and a store of the same place: the
function matched at once, in that order, and with Android's own `CColourSet UnderWater;` (the draft had reused another
local for its slot, which wasn't needed). Android's compiler removes the lot, so its decompilation has only the
declaration left. It's 2026-11-13-0407's rule (a local Android declares and never uses names a subexpression) for a
constant: an unused `const` with the value 1.0f or 0 is a factor or a term of statements that compile to nothing
there and to self-copies here.
