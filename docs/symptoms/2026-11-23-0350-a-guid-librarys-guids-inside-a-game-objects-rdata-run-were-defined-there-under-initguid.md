# A GUID library's GUIDs inside a game object's `.rdata` run were defined there under INITGUID

Family: data

**Symptom:** config/libraries/ places a block of GUIDs from Uuid.lib, dxguid.lib or strmiids.lib, but in the
original the block sits between one game object's own `.rdata` and its strings (`link7.py --compare`'s
data-layout.txt shows that object's run cut in two, or the library member "displaced" among game objects). LINK puts
a library member's data after every object's, so the original can't have pulled them: UserTracks.cpp's run
(85f43c-860ad0) has Uuid.lib's shguids.obj GUIDs (860178-860a88) in it.

**Try:** read the header under INITGUID in that file. cl 13 emits a header's selectany GUIDs in the reverse of their
definition order, so the run's order says the header and where it was read: ShlGuid.h's 145 came out exactly as the
original's with `<initguid.h>`, `<shlguid.h>` ahead of wmsdk.h (whose GUIDs come first) and of `<shlobj.h>` (which reads
ShlGuid.h only without INITGUID). Headers read after INITGUID define their GUIDs too (dinput.h's 51 through
Frontend.h's controllerconfig.h), so whatever the original has elsewhere has to be read before it.
