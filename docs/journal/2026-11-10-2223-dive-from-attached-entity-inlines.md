# 2026-11-10: CTaskComplexDiveFromAttachedEntityAndGetUp's inline members

**Done (#69):** `CTaskComplexDiveFromAttachedEntityAndGetUp`'s constructor (492e20), `Clone` (492e70), `GetTaskType`
(492ee0) and destructor (492f10), accepted from `src/Game/EventHandler/EventHandler.cpp`.

**What it took:** the four were out of line in TaskCollisionResponse.cpp, where cl inlined the base class's constructor into
ours and gave it an exception frame (0x7b bytes against the original's 0x50). The originals call
`CTaskComplexEvasiveDiveAndGetUp`'s constructor and destructor instead, and sit together with the `??_G` (492ef0) in another
file's run of inline copies, so they were inline in the class, as Android's header has them. With them there,
EventHandler.cpp, which constructs the task and can't see the base class's bodies, emits all five byte for byte. The vtable's
entries went first (`GetTaskType`, `Clone`), then a build, then the destructor and constructor.

TaskCollisionResponse.cpp no longer emits the `??_G`, so its row (from #1553) moved to EventHandler.cpp's files in
`config/matched/` and `config/labels/`, as accepting it there would have written.
