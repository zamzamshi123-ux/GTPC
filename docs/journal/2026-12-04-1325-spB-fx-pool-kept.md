# 2026-12-04: the effects pool isn't shrunk after loading (GTA_FIXES, from SilentPatch, spB, #5007)

**Done.** SilentPatch's "heap corruption fix" (SilentPatch for GTA SA, MIT, by Silent, used with his permission; its
changelog: "a heap corruption in one place is now fixed (did not affect gameplay but could potentially make the game
crash)"). SilentPatch NOPs the 5-byte call at 5c25d3 and names nothing else. In our build that address is in
`FxManager_c::LoadFxProject` (fxLoad.cpp): `lea ecx, [ebp+0xac]; call 4a9cd0`, the call to
`m_fxMemPool.Optimise()` (`FxMemoryPool_c::Optimise`, 4a9cd0), its only caller.

**Cause, in our source.** `FxMemoryPool_c::Init` mallocs a 1 MB pool, and everything the effects project loads is
carved out of it by `GetMem`: `FxManager_c::Init`'s emitter particles (`FxEmitterPrt_c::operator new[]`), the system
and emitter blueprints (`FxSystemBP_c`, `FxEmitterBP_c::operator new`), the infos and their key and time tables, the
blueprints' bounding spheres (`FxSphere_c::operator new(.., 0)`). At the end of the load `Optimise` reallocs the pool
down to the bytes used (`CMemoryMgr::Realloc`, the C library's `realloc`). Nothing keeps a shrinking `realloc` in
place; if the block moves, every one of those pointers is into freed memory, which the game reads and writes for the
rest of the run. PC's heap happens to shrink in place, so nothing showed there; the Linux port saw the move under
qemu-user and already skips the shrink under `GTA_PORT` (#4660).

Nothing else in src/ explained 5c25d3: no `GetMem` runs after the load (`UnloadFxProject`, which would reuse the pool,
has no caller), and the pool's spheres are never deleted (the deletes are `FxSystem_c`'s malloc'd ones).

**The change.** `Optimise`'s `#if defined(GTA_PORT)` becomes `#if defined(GTA_PORT) || defined(GTA_FIXES)`, with the
credit: the fixed build keeps the whole pool as the ports and Android do, at the cost of the unused part of 1 MB. The
original shrink stays in the `#else`. The matching builds define neither: same bytes.

**Next.** #5007's list.
