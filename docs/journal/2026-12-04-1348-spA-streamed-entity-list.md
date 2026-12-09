# 2026-12-04: the streamed entity list holds 1250 entities, so the world doesn't flicker looking down (GTA_FIXES, from SilentPatch, spA, #5007)

**Done.** SilentPatch's "bigger streamed entity linked lists" (SilentPatch for GTA SA, MIT, by Silent, used with his
permission), rewritten as plain source under `GTA_FIXES`: `NUM_RW_OBJECT_INSTANCES` (Streaming.h) is 1250 in place of
1000.

**Cause, in our source.** `CStreaming::Init2` makes `ms_rwObjectInstances`, the list of the entities (other than peds
and vehicles) that have their RenderWare object, with `NUM_RW_OBJECT_INSTANCES` (1000) links: the original's
`push 0x2ee0` and `mov ecx, 0x2ee0` at 5b8e54 and 5b8eaf are its 12000 bytes, 12 a `CLink<CEntity *>`.
`CEntity::CreateRwObject` adds each entity it gives a RenderWare object through `CStreaming::AddEntity`, and when the
list is full `AddEntity` deletes the RenderWare object of the entity rendered longest ago that isn't being rendered
(`bImBeingRendered`) to make room. With a high draw distance and the camera looking down (from a plane or a
helicopter) more than 1000 buildings and objects can be in view at once, so making one's object deletes another's that
is still in view, which is made again on a later frame: the world flickers.

**The change.** Under `#if defined(GTA_FIXES)` the list has 1250 links (15000 bytes), SilentPatch's number. Nothing
else uses the define. (SilentPatch raises it only when another mod hasn't; that test is for patching and has no place
in source.)

**Checked.** The non-matching build with `--fixes` compiles and links it; the matching build is unchanged.

**Next.** #5007's list.
