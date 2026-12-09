# A draft compiled in the matching build emits the inline copies only it uses

Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-15.

Family: tools

**Symptom:** inline copies in a file's run (an event class's constructor, `Clone`, destructors and `GetEventType`, or a
one-line getter) stay in asm though the file has the class, because the only functions of the file that use them are
drafts, which the matching build doesn't compile. `CEventPedCollisionWithPlayer`'s five functions (5fed40-5fee20) and
`CEventPlayerCollisionWithPed`'s (5fee40-5fef20) are only constructed in `CCollisionEventScanner::ScanForCollisionEvents`
(604500), and `CEventAcquaintancePedLike`'s (5ff0d0-5ff170, with its `GetEventPriority` at 5ff8c0) only in
`CPedAcquaintanceScanner::AddAcquaintanceEvent` (606ba0), both drafts of PedIntelligence.cpp.

**Try:** take the `#ifdef NONMATCHING` off the draft, with a comment saying why, as `CTaskComplexUseClosestFreeScriptedAttractor::CreateFirstSubTask`
(TaskBasic.cpp) already was. The draft's own asm stays what's linked and its row stays `nonmatching`; the copies it
makes the object emit compare and accept like any other. All 16 of the event functions above matched that way, in
order: each `GetEventType` first, then `Clone`/`CloneEditable`, then the destructor and constructor (their vtable's
entries are checked against the labels, so they fail until what the vtable points to is accepted).

For the getters, compile each file of an area with all its drafts on, mask the relocations of every function the object
emits, and compare them with the still-asm functions whose next matched function is the file's (the copies come in a
run ahead of the code, `2026-11-11-0741`). Keep an address where the object has exactly one name with its bytes, that
name has no other address in the file's run, no row anywhere in `config/matched/` or `config/aliases/` has it, and no
object of a file that starts lower in `.text` emits it (the linker keeps the first object's copy). In Peds/Task that
left 43 addresses: 33 already emitted by the matching build, 10 emitted only once one draft of the file is compiled
(`emitwho`: each block on alone). All 43 compared clean. What stays uncertain is only that an original file's
still-asm functions could have emitted a name first.
