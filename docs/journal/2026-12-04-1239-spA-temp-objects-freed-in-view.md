# 2026-12-04: a full object pool frees temporary objects in view too (GTA_FIXES, from SilentPatch, spA, #5007)

**Done.** SilentPatch's fix for the vending machine crash after long use (SilentPatch for GTA SA, MIT, by Silent, used
with his permission), rewritten as plain source under `GTA_FIXES` in `CObject::TryToFreeUpTempObjects` (Object.cpp).

**Cause, in our source.** `CObject::Create` (both forms) makes the object with the pool allowed to run out; when it
does, it calls `TryToFreeUpTempObjects(NUM_TEMP_OBJECTS_TO_FREE)` (5) and tries once more. `TryToFreeUpTempObjects`
frees only `TEMP_OBJECT`s that `IsVisible` says aren't on screen. A script's objects become temporary objects at its
clean-up (`CTheScripts::CleanUpThisObject`, which gives them five and a half hours). Using a vending machine for a
long time leaves the pool full of temporary objects in view, so nothing is freed, the second try fails too and
`Create` returns NULL. Its callers don't test it: the scripts' object creation (script.cpp, script3.cpp) writes
`ObjectCreatedBy` through the NULL pointer at once.

**The change.** Under `#if defined(GTA_FIXES)`: PC's pass runs as before, and when it freed fewer than asked, a second
pass frees temporary objects whether they're in view or not, as SilentPatch does, until the count is met. When the
first pass frees enough, nothing changes.

**Checked.** The non-matching build with `--fixes` compiles and links it; the matching build is unchanged.

**Next.** #5007's list.
