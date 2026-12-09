# `__forceinline` also expands the function where the original still calls it

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.

Family: calls

**Symptom:** the original expands an inline constructor in one function (beyond cl's scoring) and calls it out of
line in another, here `CEventAcquaintancePedHateBadlyLit`'s, expanded in
`CPedAcquaintanceScanner::AddAcquaintanceEvent` (606ba0) and called from its own `CloneEditable` (5ff2e0, inside the
`new`). With the constructor `__forceinline` (2026-11-14-2304's lever), cl expands it in both, and `CloneEditable`
goes 124 bytes off.

**Try:** check every caller in the unit before relying on `__forceinline`: it held for `PlaceCouple`, whose only
caller inlines it. cl ignores where the definition is: in the class, in the .cpp ahead of the caller or after it,
the constructor is expanded in both functions. So the keyword can't give 606ba0 its inlined copy while `CloneEditable`
keeps its call; that site's inlining is still unexplained.
