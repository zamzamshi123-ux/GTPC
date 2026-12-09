# A precompiled-header payment has to sit next to the move, not just total 0 mod 64

Family: tools

**Symptom:** a change inside the precompiled header (#2103: two inline bodies in CompressedFloat.h, which the
precompiled header reaches through AnimManager.h, +6) was paid with backed declarations in other precompiled headers
for a total of exactly 64: CLightFx in specialfx.h (+53), CTagManager's RenderCB/CreateTagPipeline in tag.h (+3) and
CLoadingScreen's IsPaused/Paused in loadingscreen.h (+2). Every unit's key moved by 64 (PedGroup.cpp's 47811 to
47875, 3 mod 64 as before), count-windows.py's map says shift 0 keeps everything, and still the build differed by 8
bytes in CAEPoliceScannerAudioEntity::PlayLoadedDialogue (4e6f60: which of ecx and edx gets
CTimer::m_snTimeInMilliseconds and which AE_PS_CALL_IT_QUITS_GAP).

**Why:** only the symbols after the last payment moved by 64. Those declared between the edits moved by the running
total: +6 from CompressedFloat.h to specialfx.h, +59 from specialfx.h to tag.h and +62 from tag.h to loadingscreen.h.
4e6f60 reads something declared in that stretch (not traced further). Measured with scratch `extern` pads (never
committed), on the unit alone:
- 58 right after CompressedFloat.h's bodies, or in specialfx.h at CLightFx's place: matches. So the stretch between
  CompressedFloat.h and specialfx.h, at +6, doesn't matter to it;
- the payment in tag.h and loadingscreen.h: differs; with 64 more after loadingscreen.h (+128 at the end): differs;
- the unit alone at +64 by `/FI` (which comes ahead of the precompiled header, so CTimer moves too): matches.

So a top-of-file map is exact for a precompiled-header change only when the whole change, move and payment, sits at
one place in the precompiled header's order, or when every stretch between its parts moves by 0 mod 64 too.

**Try:** put the payment ahead of the move in the precompiled header's order, or right after it, not after headers
that come later in `src/Game/precompiled.h`. Here the last +5 went to TxdStore.h (CTxdStore::GetTxdHashKey and
GetTxdName, the DWARF's TxdStore.h:52, :58) and AnimBlendAssocGroup.h (GetGroupId, :26), which come ahead of
AnimManager.h, and every fragile function kept with try-func. Check with try-func, not the map: the map can't see where
in the precompiled header the symbols move.
