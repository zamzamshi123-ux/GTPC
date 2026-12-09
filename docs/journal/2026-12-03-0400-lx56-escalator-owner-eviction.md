# 2026-12-03: evicting an escalator's owner no longer deletes its steps in the middle of the world scan (GTA_FIXES, lx56, #4860)

Part of #4427. The user's Linux port (i386, Vulkan, GTA_FIXES on) crashed twice under gdb in Commerce, both times in the
same place: SIGSEGV in `CEntity::CreateRwObject` (Entity.cpp:402, `RwObjectGetType(m_pRwObject)`) with `m_pRwObject`
NULL, called from `CRenderer::SetupMapEntityVisibility` <- `ScanSectorList(94, 27)`. Both entities were CObjects of
model 1656 (`Esc_step`, multiobj.ide) with area 13 (`AREA_EVERYWHERE`, which `CObject::Init` gives every object), at
(1716.4, -1618.4) and (1728.0, -1619.9). Their models were loaded. In the second dump `m_pMat` was an identity matrix
with a zero translation, which is what an object that has already been destroyed looks like. The user says speedrunners
hit this crash on the original PC game from time to time, so it's PC's own bug.

**Cause.** Commerce has two escalators. Their owners are model 3743 buildings, and the escalators' centres are
(1716.4, -1618.9) and (1728.0, -1618.9). An escalator is its owner's 2d effect: `CreateEffects` adds it, and while
the camera is within 20 units of it, `CEscalator::Update` keeps its step objects in the world. The owner's
`CEntity::DeleteRwObject` calls `RemoveEscalatorsForEntity`, which calls `CEscalator::SwitchOff`, which deletes every
step. `CStreaming::AddEntity`, called by every `CreateRwObject`, deletes the RwObject of the oldest entity that isn't
being rendered when `ms_rwObjectInstances` (1000 links) is full. Most `CreateRwObject` calls come from the renderer's
world scan. So when the list is full (a high draw distance) and an escalator's owner is the oldest entity (off screen),
creating any entity's RwObject deletes the steps while the scan is still using them:
- if the entity being created is one of those steps (the renderer re-creating a step's RwObject that was evicted
  earlier), it is destroyed inside its own `CreateRwObject`, and line 402 reads its NULL `m_pRwObject`. That's the
  user's crash;
- steps already on this frame's render lists are freed, and `CRenderer::PreRender` then calls into them.

**Reproduced** with the scene hook (`scene-hook.patch`, camera at (1716, -1630, 22) looking at the escalators) and a
scratch build that sets the list's size from an environment variable, with log lines for escalators switching on and
off and for owners being evicted (none of this is committed). A smaller list makes eviction more likely in the
headless scene, which has no traffic and a 800x600 view.
- GTA_FIXES off, 400 links: both escalators switch on, then `AddEntity` for models 5619 and 5605 evicts both owners
  (`escalator 1 off`, `escalator 0 off`), and the game dies with signal 11 in `CRenderer::PreRender` on the freed steps.
  At 350 links: 6 owner evictions, then signal 11. At 450 and 600 links, no owner was evicted in the run, so no crash.
- GTA_FIXES on (this change), 350, 400 and 450 links: both escalators on, no owner evicted, no crash, and the scene
  reaches "ready".
The exact gdb variant (the step being created is itself deleted) wasn't hit headless. It is the same path with a
different victim.

**The change.** Under `#if defined(GTA_FIXES)`, with the original in `#else`: `AddEntity`'s eviction skips an entity
that owns an active escalator (`bUsed && bActive`). It looks for the next one, or gives no link, as it does when every
entity is being rendered. `DeleteLeastUsedEntityRwObject` is left alone: it runs from the streaming update before the
render list is built, and there `SwitchOff` deleting the steps is safe. The matching builds are unchanged.
