# A header that must stay free of windows.h can still declare DirectX-typed functions, with long for HRESULT and structs by their tag

Family: tools

**Symptom:** a function or global defined in a Windows-only unit (osw.cpp, AEAudioUtility.cpp) has `HRESULT`,
`DIMOUSESTATE2 *`, `D3DGAMMARAMP` or `LARGE_INTEGER` in its type, so its callers declare their own copies, often with
`void` or another type to dodge the Windows headers. Under the 2026-11-24 ruling those copies are declarations outside
their home, but the home header is read by units that mustn't include `<windows.h>` or the DirectX headers.

**Try:** declare them in the home with types that need no Windows header and mangle the same:

- **HRESULT is a typedef of `long`**, which MSVC decorates as `J` either way. osw.h has
  `long DInput_InitMouseDevice(bool exclusive);  // an HRESULT` and `long DInput8_GetMouseState(...)` (osw.h:45, 47),
  where osw.cpp:1639 defines `HRESULT DInput_InitMouseDevice(bool exclusive)`.
- **A struct by its tag.** `DIMOUSESTATE2` and `D3DGAMMARAMP` are typedefs of `struct _DIMOUSESTATE2` and
  `struct _D3DGAMMARAMP`, so `long DInput8_GetMouseState(struct _DIMOUSESTATE2 *state);` (osw.h:47) and
  `extern "C" struct _D3DGAMMARAMP savedGamma;` (osw.h:31) need no definition of the struct. The decorated name is
  the tag's in both cases.
- **A union by its tag.** xpr (#4086) declared `extern union _LARGE_INTEGER Frequency;` in Audio/AEAudioUtility.h
  (AEAudioUtility.h:11).

osw (#4084) gave 17 of osw.cpp's functions and globals this one home in win/osw.h, and two more a home in win/win.h next
to their types (PsGlobal beside psGlobalType, AllValidWinJoys beside CJoySticks). It replaced the callers' copies in 15
units with the same bytes. Keep the linkage of the definition: osw.cpp defines `savedGamma` inside `extern "C" {}`, so
the home says `extern "C"` too. A header that needs a type from a game header can include that header: osw.h includes
skeleton.h for gtaTranslateShiftKey's `RsKeyCodes` (osw.h:4-5).

Where the copy's types differed from the definition's, the callers follow the definition; see
[11-24-1405 (a copy's signature)](2026-11-24-1405-a-declaration-copys-signature-can-disagree-with-its-definition-unseen-so-the-home-takes-the-definitions-and-a-callers-local-may-need-its-type.md).
ControllerConfig 52fe10's room went from -10..+2 to -0..+1 with osw.h included where its two copies were. Right after
win.h it was 0..0.
