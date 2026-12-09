# 2026-11-28: the EAX GUIDs from the EAX 4.0 SDK's eax.h (sdki, on #4296)

**Done**
- #4296 (adt) had written out the 22 EAX GUIDs by hand. AEAudioChannel.cpp now gets them from Creative's `eax.h` (rev
  1.6.3, `deps/eax40/include`) instead, included after `<initguid.h>` at the end of the file's includes.
- The include is relative (`../../../deps/eax40/include/eax.h`), as the WMF SDK's wmsdk.h is: there's no include path
  change. eax.h's own `<dsound.h>` resolves to the DirectX 9 SDK's, which the `__DSOUND_INCLUDED__` guard skips after
  AEAudioChannel.h's `<prerelease/dsound.h>`.
- AEAudioHardwarePC.cpp includes eax.h too, without INITGUID, for `EAXDirectSoundCreate8`'s declaration
  (`__declspec(dllimport)`, `extern "C"`, as ours was) and the two property-set GUIDs it reads. The hand-written
  declarations are gone.
- `config/imports/eax.def` stays, as there's no eax.lib.

**Learned**
- eax.h's 22 GUIDs, compared byte for byte with the compact exe's 85eedc-85f03c, are equal in reverse order:
  85eedc is EAX_RINGMODULATOR_EFFECT ... 85f02c is CLSID_EAXDirectSound.
- The header reproduces #4296's block. The build matches, with the same .rdata under `link7.py --compare` (0x8c3
  differ) and data-coverage at 0x483, as #4296 measured.

**Next**
- Find Creative's eax.lib, so eax.def can go.
