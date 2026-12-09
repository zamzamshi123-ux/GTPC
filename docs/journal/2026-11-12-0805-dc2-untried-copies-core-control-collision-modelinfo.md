# Untried copies in Core, Control, Collision, Maths and ModelInfo (dc2)

**Done:** listed the game functions in those folders with no row in `config/matched` (counting the `funclets` column as
matched, which takes the `eh_unwind_*` slots out), at least 16 bytes, not rewritten, not in an open PR: 295. Compared each
slot's bytes, relocations masked, with every function COMDAT of the object whose matched code comes after it, then aligned
each object's section order with the slots between its matched anchors (as symptom 0644 does). 33 match, config rows only:

- ModelInfo.cpp's `CStore` copies (23): `Init`, `GetNextItem` and `SetItemsUsed` of the atomic, damage-atomic, LOD-atomic,
  time, LOD-time, weapon, clump, vehicle and ped stores, `4c5ce0`-`4c5fc0`, one mapping only.
- ColStore.cpp's `CPool<ColDef>::Flush` (`410610`) and `~CPool` (`410fe0`): the same bytes, the destructor between the pool's
  constructor and `New` in the object as at `410f80`-`411030`, so `Flush` takes the other slot of the run.
- Stats.cpp's `CTagManager::GetNumTags`, `CMenuSystem::NumMenusInUse`, `CStuntJumpManager::GetNumStuntJumps` (`558db0`-`558dd0`),
  which Stats.obj alone (or first) emits.
- script8.cpp's `acosf` and `CMaths::ACos` (`48de40`, `48de50`), script10.cpp's `~CQuaternion` (`46a290`), and `powf`
  (`46fff0`) next to Init_overlay.cpp's `CMaths::Pow` at `470000`.
- Camera.cpp's `CCutsceneMgr::UsesLodMultiplier` (`5099f0`), which `CCamera::Process` already calls.

**Learned:** declaring Android's `CRenderer::GetLodDistanceScale` and `CPostEffects::SpeedFXDisableForThisFrame` brings out
`5099b0` and `5099e0` but moves `Process_DW_CamManCam`'s stack slots (symptom 0805), so both stay in asm.
`CStats::GetStatID` (`558de0`, Android's body) matches, but its two string literals flip `ConstructStatLine` (`55a780`, 3
bytes), the #1259 pad's function, so it goes in a pull request of its own that says so.

**Decided:** left carctrl.cpp's `CNodeAddress`/`CLinkAddress` copies (`420900`, `420910`, `4209b0`, `4209c0`, unique by the
object's order) as carctrl.cpp is zsrv's; `411a70` (`CMatrix::GetUp`, between other files' copies in Collision.cpp's run);
slots where several of the object's names fit in order (`411da0`-`411dc0`, `417f10`, `4859c0`, `404480`), and the Pools.cpp
and Placeable.cpp pool copies, which an open PR's unit is.

**Next:** Camera.cpp's run (`509860`-`509a20`) is in another order than our object's, so the getters there need their Android
classes found by hand; `RightShoulder2JustDown` (`509820`) only comes out of the `Process_Editor` draft.
