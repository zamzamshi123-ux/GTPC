# libGTASA's symbol binding decides a `.cpp` definition's `inline` spelling: a strong `T` symbol is a plain definition, and a weak `W` one an inline

Family: calls

**Symptom:** a `.cpp` defines a member out of its class as `inline`, or a body moved out of a header is given that
keyword, and the build matches with or without it. cl 13 at `/O2` (which includes `/Ob2`) expands a plain definition
in its own unit as readily as an `inline` one, and writes the same out-of-line copy, so PC's bytes can't tell the two
spellings apart. In LINK 7's map the two differ only in the `i` flag of the definition's row. aud117 found this on
#4282's four moved bodies (#3750 7228300570): try-func gave 0 failed on both units and the build matched
either way.

**Try:** read the symbol's binding in both retail `libGTASA.so` files (`llvm-nm -D`, armv7 and arm64) and spell the
definition the way the binding says:

- **`T` (strong, a plain definition).** Write it without `inline`, as Android almost always has it. Every definition
  in the table below is `T` on both arches.
- **`W` (weak, an inline or in-class body).** libGTASA has 2191 such bodies (aud117's count). Keep the `inline` or
  the in-class body.
- **No symbol** (the DWARF has only declarations, or only an inlined abstract instance with no `low_pc`, or the code is
  PC-only). The binaries can't decide, so leave it as it is.

Three PRs dropped the keyword this way. Each built `matches` (23343eaae1b8ec10) and `try-func --all` failed none.
LINK 7's real and emulated maps kept every symbol, order, address and object, and only the rows' flag went from
`f i` to `f`:

| PR | pass | definitions (all `T`/`T` in libGTASA, plain in Android) | measured |
|-|-|-|-|
| #4285 | aud117 | CPlayerPedDataSaveStructure::Construct, Extract (savegame_overlay.cpp:475, :483); CPPTriPlantBuffer's constructor and destructor (PC_GrassRenderer.cpp:229, :237) | own 18 =, `.text` 0x3f2bcb =, seq3 477 = |
| #4292 | inl | PedAttractor.cpp's ten (CPedTaskPair::Flush :26, CPedAttractor's ComputeFreeSlot :68, GetNoOfRegisteredPeds :73, ComputeAttractTime :225, ComputeDeltaPos :234, ComputeDeltaHeading :239, CPedAttractorManager's ComputeEffectPos :1385, ComputeEffectUseDir :1390, ComputeEffectQueueDir :1395, ComputeEffectForwardDir :1449) and CWaterLevel::RenderAndEmptyRenderBuffer (WaterLevel.cpp:2860; WaterLevel.h:246's `static inline` declaration lost its `inline` too) | 35958 map rows the same; functions counted 11728 → 11739, own out of place 18 =; seq3 438 =; cwprobe JSON the same but for the head sha |
| #4295 | inl2 | TaskCar.cpp's CTaskSimpleCarDrive::AbortIK (:2967), GetPedsBopInfo (:3310), IsBopping (:3323), UpdateBopping (:3372) | four rows' flag at 63c640, 63c8b0, 63c8e0, 63c900; functions 11741 → 11745, own 18 =; seq3 436 =; `emu.exe` differs only in 5 timestamp and PDB-age bytes |

A definition without `inline` is counted among the unit's own functions by `link7.py --compare`, which is why the
function totals go up while the out-of-place count stays at 18. hdm's and aud119's moves in #4290 (StopBopping at
TaskCar.cpp:3366, CJoySticks::ClearJoyInfo at osw.cpp:180) were written plain from the start for the same reason
(all `T`).

**What's kept, and why** (inl's survey of every `inline` and `__forceinline` in `src/**/*.cpp`, 37 + 1, before
#4292). 22 `inline` lines are left on main 7e5aa8499, none of them with a strong libGTASA symbol:

- **Declarations only in the DWARF:** CCam::ClipBeta (Camera.cpp:793), CRenderer::SetupVehiclePedLights
  (Renderer.cpp:450), CVisibilityPlugins::RenderVehicleCB_ControlRenderMultiPassLOD (VisibilityPlugins.cpp:89) and
  CStreaming::RequestTxd (streaming.cpp:158, which is #4199's).
- **Inlined only** (an abstract instance with no `low_pc`): CSprite::CheckSpriteBufferLoad (Sprite.cpp:79), InHeap
  (MemoryMgr.cpp:68) and FindWaveMultiplierFromDistToCam (WaterLevel.cpp:1531).
- **PC-only:** Entity.cpp's UpdateAtomicDNColours and UpdateClumpDNColours, StencilShadows.cpp's three, and
  TexturePool.cpp's ten D3D9 pool members.
- **Proven:** CPopulation::PlaceCouple's `__forceinline` (Population.cpp:2172, #2536). cl 13 refuses any callee above a
  hard-coded cost before it scores it, and only `__forceinline` skips that check.

inl2 found nothing more in the class once #4295 landed: the `inline` `.cpp` sweep is done.

**The same binding limits the header-to-`.cpp` lever.** A body libGTASA has as `T` but PC never calls can't move to
the `.cpp`. A plain definition always gets a copy written out, and the original has no code for it. That blocks
CFont::GetHeight and CVehicle::ReduceVehicleDamage beyond their count costs (hdm, #3750 7228818924;
[the next file](2026-11-28-0151-a-header-body-moved-to-its-cpp-takes-its-symbols-from-every-reader-so-each-move-frees-count-room-and-shifts-it-between-units.md)).
This follows on from doc66's
[*a header body that libGTASA's DWARF and Android define in the .cpp goes there*](2026-11-27-2129-a-header-body-that-libgtasas-dwarf-and-android-define-in-the-cpp-goes-there-and-takes-its-symbols-out-of-every-other-reader.md),
whose "spell it as the binaries do" point is this rule's first case.
