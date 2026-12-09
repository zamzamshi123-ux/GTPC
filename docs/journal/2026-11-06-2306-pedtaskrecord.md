# 2026-11-06: CPedScriptedTaskRecord from source, but for Process

**Done.** 13 of 15 functions of `Game/Peds/PedTaskRecord.cpp` (#241) match. `Process` is a draft that's three bytes long, and
`608780` stays in asm: it's a bare `ret` that `CPedType` refers to, so it belongs to that file's chunk if anything. Partial
headers for `CPedIntelligence`, `CTaskManager` and `CEventGroup` came with it.

**Learned.** `GetRecordAssociatedWithEvent` and `GetRecordAssociatedWithTask` keep a result in a local and `break`, where
Android returns from inside the loop. In `Process` the stages are an `if` chain, not a `switch`, and the non-vacant case is a
block rather than a `continue`.

**Decided.** `Process` went to a draft after about 15 tries: its comment lists them. What's left is one load, but no source
tried both shares `m_pEvent` from the vacancy test and keeps the compiler from jumping past the `m_pPed` test.

**Next.** `Process` once there's an idea for that test, then `CTaskManager`.
