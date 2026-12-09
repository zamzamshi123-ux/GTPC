# Freed symbols wrap mod 64: aim header removals at a window, not at "as many as possible"

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-14.

Family: tools

**Symptom:** dropping invented inline getters from a widely included header to buy count room (symptom
2026-11-12-2353) can leave a count-fragile function with LESS room than before, or break it. Each in-class getter is
exactly 3 symbols (11 dropped from AnimBlendAssociation.h moved PedGroup's single matching bucket by exactly 33). Dropping
all 20 invented getters in Camera.cpp's headers (60 symbols) is +4 mod 64: before #2100 that took Process_DW_CamManCam
(51b120) from 6 symbols of upward room to 2; after #2100 re-centred Camera.cpp, dropping even 11 broke both 51b120 and
ProcessArrestCamOne (518500). A plain `nsweep.py` (pads at line 1 of the unit) doesn't predict a header removal for
518500 either: some of its critical symbols sit ahead of AnimBlendAssociation.h and some after, so the header change
moves them apart, where a line-1 pad moves them together.

**Try:** sweep the reserve in the header itself: from the state with the most getters dropped, insert N copies of a
getter where they were (`nsweep.py --file src/Game/Animation/AnimBlendAssociation.h --before 'void SetBlendAmount\(float'
--decl '    bool zzG{k}() {{ return m_bRunning; }}' --n 0-11`; the doubled braces are format escapes). Each N is "keep N"
and costs a couple of minutes in total for Camera.cpp. Choose a kept count where every count-fragile function matches,
check that choice with ordinary line-1 sweeps for headroom, then re-tune the pads. After #2100, dropping 0, 1, 2, 6 or 7
getters keeps Camera.cpp. Dropping 2 (IsDeleteFadedOut, IsFadeOutWhenDone) took Camera.cpp's three count-fragile functions
together from 4 up / 7 down to 10 / 2 on f282ce181. Process_DW_HeliChaseCam (51a740, matched in #2106) is the third of
them: 4 / 8 before, 10 / 2 after. The other 18 have Android forms that were checked to match, and they make up a reserve to swap when a PR adds
declarations.
