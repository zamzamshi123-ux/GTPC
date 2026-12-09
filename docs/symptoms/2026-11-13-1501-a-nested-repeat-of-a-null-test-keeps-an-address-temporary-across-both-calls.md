# A nested repeat of a NULL test keeps an address temporary across both calls

Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.

Family: locals

**Symptom:** two callee-saved registers are swapped between `this` and the address of a member that's passed to calls
all through the function, and another member's address is computed with a `lea` at each call in one part of the
function where the original computes it once into a callee-saved register (`lea ebp, [esi + 10h]`, then `push ebp`
at each call), with a parameter loaded into that register only after that part, in each of its exits. The allocator's
log has the address temporary as one range across the LAST part's two calls instead (`tv241 prio=38`, ebx), and that
range lifts the other address's priority above `this` (118 against 111). In
`CTaskInteriorBeInHouse::GetInfoForPedToUse` (6750a0) the last part was Android's nested
`if (info == NULL) { Find(1, &info, &interior); ...; if (info == NULL) { Find(2, &info, &interior); ... } }`.

**Try:** write the repeated test as consecutive `if`s at the same level. Nested, the second call's block has the first
as its only predecessor, so the common subexpression's range runs through both; as two `if`s the second test is a block
of its own (cl threads the first test's jump straight to the end on the flags, so the code is the same), that range
goes, and the earlier part's temporary gets the callee-saved register as in the original. 6750a0 matched with this alone.
