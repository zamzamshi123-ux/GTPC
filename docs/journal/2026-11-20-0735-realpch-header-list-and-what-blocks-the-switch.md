# 2026-11-20: realpch, the precompiled header list and what blocks the switch (#2746, #3382)

**Done:** steps 1-3 of adopting the original's real precompiled header landed or are open: #3552 (one SinTabel body),
#3553 (the stand-in classes), #3556 (UserTracks.cpp's and TexturePool.cpp's clashes). Then the list was chosen and the
fragile functions were measured under it. Nothing in the build changes here: this entry and its symptom
(docs/symptoms/2026-11-20-0735-*) are the results.

**Learned:**
- **The list:** pchbss's 19 headers and ColStore.h. ColStore.h's three #3382 bodies go back in the class with ColStore.cpp's
  `.bss` unchanged and its functions matching.
  - GenericGameStorage.h stays out: its windows.h breaks MemoryMgr.h's and MemoryHeap.h's `MoveMemory`.
  - Camera.h, handlingMgr.h and what includes them stay out (pchbss).
  - World.h and ModelInfo.h's #3382 cases stay as they are (ModelInfo.h includes Camera.h through BaseModelInfo.h).
- **Under that list the build compiles and links**, with nine functions differing:
  - Seven have windows: PedGroup's 5f8180 at +6..+11, Camera's four at -20..-18, AEPoliceScanner, Stats, and
    StencilShadows.cpp's RenderStencilShadowVolumes (710d50, a new one).
  - CStreaming::RequestModel (4087e0) is an inlining change, fixed by defining #3258's `RequestTxd` in streaming.cpp.
  - CCarAI::UpdateCarAI (41da30) has no window. No pad of any kind or size changes it: not ahead of the unit, nor
    anywhere in the precompiled header, nor inside CStreaming. Only removing about 120 or more of CStreaming's
    declarations does, and they're all Android's.
- A payment of +11 inside the precompiled header lands PedGroup, Stats and the wide-window units together. The pool of
  libGTASA-only declarations in the precompiled headers is about 70 symbols (in the symptom).

**Decided:** the build keeps the empty precompiled header. As the maintainer set it, the switch stops when a function
can't be paid with backed changes, and UpdateCarAI can't be. That also holds back the re-pay (step 5): its payments
only fit the real header, so they would break today's build on their own.

**Next:**
- Find UpdateCarAI's form for the real header. It's #2674's open question, which GetPosition() temporaries the
  original holds, now asked with Streaming.h precompiled: a KeepIt retune would be a FAKEMATCH, not a backed payment.
- Then, in one pull request: the list as `src/Game/...` header and build.py's PCH_HEADER; RequestTxd in streaming.cpp;
  +11 in the precompiled headers' DWARF-only declarations; Camera.cpp's, AEPoliceScannerAudioEntity.cpp's and
  StencilShadows.cpp's own payments; and ColStore.h's bodies.
- After it: streaming.cpp's and AnimManager.cpp's definitions in the reverse of the original's order, and
  `data-rows.py bss`.
