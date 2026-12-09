# CustomBuildingPipeline.cpp (#223)

Done: all of `CCustomBuildingPipeline` from Android's source, with PC's D3D9 code from the asm. 24 functions in the chunk:
the 20 that are this file's match, plus `CCustomCarEnvMapPipeline::DuplicateCustomEnvMapPipeMaterialData` (filed here by a
misplaced label, written in `CustomCarEnvMapPipeline.cpp`) and the constructor and destructor from
`CustomBuildingDNPipeline.cpp`'s chunk (#222). The four 16-byte functions at `5d7e80`..`5d7eb0` stay in asm: they're
`CustomBuildingRenderer.cpp`'s (two `m_fDNBalanceParam` setters and, likely, `CCustomBuildingRenderer`'s constructor and
destructor).

Learned:
- `cl` emits a function that calls one defined further down after its callees, which is what reorders this file and puts
  its constructor and destructor at the end of the previous file's range (symptoms).
- The `GetFxEnvShininess` label was on the wrong function (symptoms); renamed across `asm/` (11 files, five of them
  `CCustomBuildingDNPipeline`'s).
- 254.0f in the render callbacks is a const global (`unk_86be90`) apart from the literal pool, as
  `*an-unfolded-constant-expression-is-a-const-global*` says.
- A static array written at several offsets fails the data check; declare it `extern` (symptoms).
- `RwTextureSetFilterMode`/`SetAddressing` on a texture come out as byte stores, in source order.

Decided: four workarounds in the two big callbacks (an argument copy for its slot, a byte read of the pass configuration,
two locals), all under #687. The headers start from #579's `CustomBuildingPipeline.h` and `main`'s
`CustomCarEnvMapPipeline.h` (from #622); `CustomBuildingRenderer.h` was left as `main` has it, as #579's `RpAtomic *`
`AtomicSetup` breaks the link without #579's own `.cpp`.

Next: `DNInstance` (`5d5fe0`) and `sub_5D80D0` (`5d80d0`) are the same instance routine as `sub_5D73A0`, and
`CustomBuildingDNPipeline`'s render callback reads the pass configuration the same way.
