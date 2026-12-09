# 2026-11-23: col, the COLMISSION colours: no PC-plausible payment fits (#2746)

**Asked:** asm/rdata's 859f2c, 85a32c, 866968 and 872680 (the unread colour copies in script4.cpp, script9.cpp,
Radar.cpp and Shadows.cpp, symptom 2026-11-21-0826) from source. That means specialfx.h's COLMISSION\* as Android has
them, the reads as Android's text has them, and the +4 in the precompiled header paid with backed declarations next to
specialfx.h (fmc's 2026-11-23-0600).

**Outcome:** no code change. The colours and a 64-symbol payment matched with every gate, but the maintainer's
ruling (on #3903) is that mobile-only declarations don't count as a backed payment. Without them the pool can't reach 64
where the payment has to be, so the colours and the payment were reverted. The PR keeps these notes, the symptom and
data-left.md's row.

**What works, for the record** (first push of #3903, all gates passed, count-windows.py --shifts 0:0 kept all 19
fragile functions):
- specialfx.h: `static const RwRGBA` COLMISSIONMARKER, ARROW, TUBE and TORUS (Android's specialfx.h:165-168, the DWARF's
  :176-179; PC's tube alpha 32). script4.cpp (DrawScriptSpheres, COMMAND_DRAW_SPHERE), Radar.cpp (Draw3dMarkers) and
  Shadows.cpp (RenderIndicatorShadow) read COLMISSIONMARKER's red, green and blue as Android's script4.cpp:1157/:1868,
  Radar.cpp:1066 and Shadows.cpp:2196 do. The code is the same, and each file emits its copy after the header floats,
  so rows 859f20, 86695c and 872674 grow by 4 and the three asm files go. PedGroup.cpp's key (CTaskComplexSequence's
  constructor): 47937 on main, 47941 with the colours.
- script9.cpp's pair (85a32c) doesn't work even with a payment. Android's reads (script9.cpp:652-665) give its code, but
  under the precompiled header cl emits the copies torus first, and the original has the tube first. Built with
  GTASA_PCH=0, they come tube first. Swapping their definitions changes nothing. Swapping the case blocks swaps them
  but changes AddScriptCheckpoint's code.

**Where the payment has to be:** weather.h includes AEWeatherAudioEntity.h at its top, which brings AEAudioEntity.h,
AESoundManager.h and CAESound into the precompiled header. 4e6f60 (PlayLoadedDialogue) reads them (its unit's numbers
11247-11549). A fit of 64 that paid 21 after that include (CWeather's Stored\_\*, PC_PlantsMgr.h's two
_ProcessEntryCollisionData, tag.h's RenderCB/CreateTagPipeline, loadingscreen.h's IsPaused/Paused) lost 4e6f60 alone.
Scratch pads (never committed) showed it matches only with all 64 ahead of the include; 43 to 63 there all differ
([symptom](../symptoms/2026-11-23-0640-weathers-audio-headers-are-in-the-precompiled-header-so-a-payment-after-weather-h-leaves-the-scanners-sound-symbols-behind.md)).
What precedes it in the precompiled header (a preorder walk): Timer.h, dma.h, Clock.h, FileMgr.h, Draw.h, TxdStore.h,
Pool.h, Streaming.h, LinkList.h, AnimManager.h and its AnimBlend\* headers, CompressedFloat.h, Vector.h, Maths.h,
Quaternion.h, CutsceneMgr.h, Renderer.h, specialfx.h, color.h, matrix.h and pointlights.h.

**The pool ahead of weather.h** (header-pool.py --mobile --all, sorted by the ruling):
- PC-plausible, 51 with the colours: the colours 4. CLightFxs moved to its DWARF home in specialfx.h (Android's
  :359-371, the DWARF's :291-302) 32. matrix.h's CCompressedMatrix (Android's :174) 9. CMatrix's SetScale, SetRotate and
  Scale(const CVector &) (Android's :77, :89, :113) 6. matrix.h is first included by specialfx.h, so it's next to the
  move.
- No PC evidence: `typedef uint32 fakePtr` (matrix.h:11, mobile's 64-bit pointer) 1, and TxdStore.h's
  ms_curName/ms_storedName (:33-34, libGTASA's texture database) 4. Even with them it's 56.
- Mobile, ruled out: CMirrors' reflBuffer, RenderReflections and RenderReflBuffer(bool) 5, C3dMarkers::m_colDiamondMat
  2, Renderer.h's ConstructReflectionList 1, TxdStore.h's DB pointers, AddTxdSlot/3, SetCurrentTxd/2 and SetTxd/2,
  FileMgr.h's fileDataArea, ReadBytes and Read_old, and Draw.h's SetFOV/2 (mobile signatures and types). AnimBlendSequence.h's
  ABS_FLAG\_\* enum (5) is Android's alone.
- Nothing else: CompressQuaternion/DecompressQuaternion and Multiply3x3 are home moves (0), the drops there are
  functions PC defines, and Android's extra includes there are mobile or RW SDK internals (endianness.h,
  arch64define.h, bastream.h and the like). Moving AnimManager.h's enums into an AnimManagerData.h, Android's and the
  DWARF's home for them, would cost about 1.

So a PC-plausible payment needs 13 more symbols ahead of weather.h than exist. The candidates after weather.h's top
(Stored\_\* 10, PC_PlantsMgr.h 6, tag.h 3, loadingscreen.h 2) are free for a change that sits after it.

**What would unblock it:** a change to where the audio headers enter the precompiled header, or a precompiled-header
change from hdr (#pragma hdrstop) that renumbers the units. The copy-order finding is also evidence for how the
original's precompiled header worked: built without one, script9's copies come out in the original's order.

**Counts** (with the colours and the mobile payment, before the revert):
- asm/ `.rdata`: 0x3af in 14 files to 0x3a3 in 11.
- `link7.py --compare`: `.rdata` 26.81% to 27.49% of the bytes equal, 0xaaca to 0xac2b in place.
After the revert both are back to main's.

**Gates:** the first push passed all seven, gen-ide.py --check and check-build-tools.py. This revert is a docs-only
diff against main.
