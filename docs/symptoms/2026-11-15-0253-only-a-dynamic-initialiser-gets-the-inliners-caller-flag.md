# Only a dynamic initialiser gets the inliner's caller-side store bonus

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.

Family: calls

**Symptom:** an inline callee's `early` at one site is lower than its cost, argument bonuses and constant-argument
bonus explain (symptom 2026-11-15-0218), and you wonder whether something in the calling function could lower it
further, for example the way `CEventAcquaintancePedHateBadlyLit`'s constructor is expanded in
`CPedAcquaintanceScanner::AddAcquaintanceEvent` (606ba0) but called in its `CloneEditable` (5ff2e0).

**Rule (read in C2.DLL, cl 13.00.9466):** the caller-side term in the inliner's argument bonus is switched on by bit
0x40000000 of the calling function's record. Exactly one place in C2 sets it (107b863e), just before the inliner runs
on a function. It does so only for a compiler-generated dynamic initialiser (`_$E<n>`, the function that constructs a
namespace-scope or file-static object before `main`), and only when that object is one cl is trying to turn into
plain initialised data. The same flag later makes C2 rewrite the initialiser's constant stores into `.data` and drop
the function when nothing is left. An ordinary function never gets it. Nothing written in an ordinary function sets it:
not `try`/`catch`, `__try`/`__except`/`__finally`, a destructor, `setjmp`, `_alloca`, `__asm`, a function-level
`static` object, or taking a local's address. Sites inside a catch block, an `__except` filter or a `__finally` block
don't get it either.

**What the term does:** when the flag is on, the callee's `early` drops by `cost78 * w / 65534` (rounded down), where
`w` is a 16-bit share stored with the callee's inline record: `raw * 65534 / tuples + 1`, or 0 when `raw` is 0. `raw`
counts the callee's stores in its first block (its first 450 tuples) that write a constant, an address or a parameter
through its first parameter: 1 for `*p = ...`, 2 for `p[k] = ...`. It only counts when C2 sees that parameter as a
memory operand, and none of the shapes tried did that, so `raw` was 0 in all of them. The shapes were constructors of
initialised globals (constant, parameter and global stores, with and without a destructor or a call), a member
`Init()`, setters through an `int *`, by-value struct parameters, and parameters whose address is taken. So in
practice the term has been 0. The formula was checked by forcing `w` in a private copy of the logging C2: on 15
initialiser sites the drop matched `cost78 * w / 65534` exactly (for example A::A cost 30, w 0xcccc: 14 -> -10;
T::T cost 70, w 0x4ec5: 24 -> 3). In ordinary callers it stayed 0, as it should with the flag off.

**Try:** if a draft's inline verdict is off in an ordinary function, this term can't be the reason, so don't look for
a caller-side form for it. Only a static initialiser's verdicts can move with it, and by the measurements above even
those don't.
