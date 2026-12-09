# 2026-11-10: three events' CloneEditable and deleting destructor copies

**Done:** six inline copies from #55's list match, compiled from the files that already emit them, with no source change:
`CEventScriptedAttractor`'s `CloneEditable` and deleting destructor (5fef90, 5feff0) from PedIntelligence.cpp, and
`CEventAcquaintancePedRespect`'s and `CEventAcquaintancePedDislike`'s (5ff050, 5ff0b0, 5ff1d0, 5ff230) from TaskGoTo.cpp. Four more of the list's copies
match the same way: `CPedIntelligence::GetSenseRange` (4abea0) from EventHandler.cpp, `GetEventPriority` of
`CEventHealthReallyLow` and `CEventHighAngerAtPlayer` (5ff8e0, 5ff8f0) from PedIntelligence.cpp, and
`CPedScriptedTaskRecordData`'s destructor (6082e0, labelled `CPedTaskAssignment__dtor`) from PedTaskRecord.cpp.

**Left:** `CEventAcquaintancePedLike`'s copies (5ff0d0 to 5ff170, 5ff8c0) and `CEventPedCollisionWithPlayer`'s and
`CEventPlayerCollisionWithPed`'s (5fed40 to 5fef20): only drafts use them (`AddAcquaintanceEvent`,
`ScanForCollisionEvents`), so the matching build doesn't emit them.

**Learned:** an alias row whose label is a function still in asm, for a symbol the same file's object already defines,
is a copy that only needs `--accept`. Listing those (alias rows against `llvm-nm --defined-only build/src/*.obj`)
finds them across the tree.
