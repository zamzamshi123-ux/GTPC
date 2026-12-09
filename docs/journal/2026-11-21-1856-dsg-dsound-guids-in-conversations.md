# 2026-11-21: dsg, dsound.h's 52 GUIDs as conversations.cpp's (#2746)

**Done:**
- **conversations.cpp (859160-8594a0):** dsound.h's 52 GUIDs, which dxguid-data.csv's rows took from dxguid.obj, come
  from conversations.cpp including `<windows.h>`, `<initguid.h>` and the DirectX 9.0b SDK's dsound.h after its game
  headers, as #3688 did d3d9.h and ddraw.h in gamelogic.cpp. cl writes them as selectany sections ahead of the file's
  MAX_HORIZ_MOUSE_ACCEL, in the exe's order. The rows moved to config/data/Game/Control/conversations.csv; the four
  4-byte rows that split GUID_DSFX_STANDARD_PARAMEQ became one.
- The audio files' aliases to the old labels (unk_8591e0, GUID_All_Objects, unk_8592d0, unk_859340, unk_859390,
  unk_8593a0) are gone: their compiled references now resolve to conversations.cpp's symbols by name.

**Learned:**
- dat14's lead named `<prerelease/dsound.h>` (the Platform SDK's, which the audio headers include). It gives one GUID
  wrong: its IID_IDirectSoundCaptureFXAec is {174D3EB9-...}, where the exe and the DirectX 9.0b SDK have
  {AD74143D-903D-4AB7-8066-28D363036D65}. So the original's file took dsound.h from the DirectX SDK.
- conversations.cpp has none of the count-fragile functions, and no header changed, so no count window moves.

**Next:**
- rdata/00859150, the 16 zeros ahead of the GUIDs, stays (docs/data-left.md).
