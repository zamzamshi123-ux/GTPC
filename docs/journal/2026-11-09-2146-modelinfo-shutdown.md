# CModelInfo::ShutDown

**Done:** #2's `CModelInfo::ShutDown` (`4c63e0`) and the vcall thunk its member pointers go through (`??_9@$BBM@AE`,
`CModelBase__clear_0`, `4c6200`, a `jmp [eax + 1Ch]` to `Shutdown`'s slot), from Android's source. ShutDown is
FAKEMATCH #1348.

**Learned:** Android's `CStore::ForAllItemsUsed(&T::Shutdown)` calls each model's `Shutdown` through that thunk, and
`C2dEffect::Shutdown` (not virtual) is inlined. Putting Android's members in Store.h swaps two registers in
EventHandler.cpp (symptoms/2026-11-09-2146), so ShutDown uses a file-local template and a public `m_nextItem`.

**Next:** #1348; `CModelInfo::Initialise` and the stores' constructors and destructors are still in asm.
