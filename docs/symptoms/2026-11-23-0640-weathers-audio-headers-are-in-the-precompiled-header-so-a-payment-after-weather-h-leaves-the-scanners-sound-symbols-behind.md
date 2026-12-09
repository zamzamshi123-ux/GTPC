# weather.h's audio headers are in the precompiled header, so a payment after weather.h leaves the scanner's sound symbols behind

Family: tools

**Symptom:** a +4 in specialfx.h (the COLMISSION\* colours, #2746) was paid to exactly 64 with backed declarations in
specialfx.h (CLightFxs, m_colDiamondMat, CMirrors' reflection members: 39, the last two mobile-only), weather.h (CWeather's Stored\_\*: 10),
PC_PlantsMgr.h (the DWARF's two _ProcessEntryCollisionData: 6), tag.h (3) and loadingscreen.h (2). PedGroup.cpp's key
went from 47937 to 48001, and every count-fragile function kept its bytes under try-func but
CAEPoliceScannerAudioEntity::PlayLoadedDialogue (4e6f60), as in fmc's first fit
([2026-11-23-0600](2026-11-23-0600-a-precompiled-header-payment-has-to-sit-next-to-the-move-not-just-total-64.md)).

**Why:** weather.h includes AEWeatherAudioEntity.h at its top, which brings AEAudioEntity.h, AESoundManager.h and
AEBasicDefinitions.h into the precompiled header (a preorder walk of precompiled.h's includes). PlayLoadedDialogue reads
CAESound's constructor, destructor and Initialise, AESoundManager and CAEAudioEntity::m_pAudioEventVolumes, all from
there (il-dump.py --function: 11247-11549 in its unit, between specialfx.h's CMatrix at 10197 and the unit's own
statics at 13680). A payment after that include moves the unit's own symbols but not those. Measured with scratch
`extern`s (never committed): with specialfx.h's 43 in place, p pads at the end of pointlights.h and 21 - p at the end
of loadingscreen.h, 4e6f60 matches at p = 21 (64 ahead of the audio headers) and differs at every p from 0 to 20. So
its window is the one value: what's paid ahead of weather.h's include has to be 0 mod 64 by itself.

**Try:** for a change ahead of weather.h in the precompiled header, pay all of it ahead of weather.h's include too.
Walk the precompiled header's includes before choosing: a header's place there is where its first includer puts it,
not where precompiled.h lists it (matrix.h's is specialfx.h's, Rect.h's is entryexits.h's, after the audio headers).
Mobile-only declarations don't count (maintainer, #3903). That leaves 51 PC-plausible symbols ahead of weather.h for
the COLMISSION change (col's journal 2026-11-23-0640 lists them), which isn't enough.

**And:** under the precompiled header, cl emits the copies of two header `static const` aggregates a unit reads in the
reverse of the order the unit first reads them: script9.cpp's AddScriptCheckpoint reads COLMISSIONTUBE, then
COLMISSIONTORUS, and its `.rdata` has the torus first. Swapping their definitions changed nothing, swapping the two
case blocks swapped them (and the code), and built with GTASA_PCH=0 the tube comes first, as the original's 85a32c has
it. So a header constant's copy order is one more thing that tells how the original's precompiled header worked.
