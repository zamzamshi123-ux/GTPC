# A declaration copy's signature can disagree with its definition unseen, so the home takes the definition's, and a caller's local may need its type

Family: calls

**Symptom:** a function or class is declared in two or more places, in the callers' .cpp files or in two headers, and
the copies disagree with each other and with the definition: `void` where the definition returns `bool`, `unsigned`
where it takes `Int32`, `bool8` where it takes `bool`. The build matched with every copy, so nothing showed it. Each
copy has its own mangled name, which reaches the definition's address through its own row in config/aliases.

**Try:** give the declaration one home, the defining unit's header with the definition's own signature, and have every
caller include it. Where the difference is one the bytes can't see, the callers' code stays the same and they now
reference the matched name:

- **An unused return.** Game.cpp's `bool CdStreamInit(int32)` copy, where eecdstream_osw.cpp:440 defines `void`, is
  now IOP/cdstream/CdStream.h's `void CdStreamInit(int numChannels);` (CdStream.h:19; hom, #4083). xpr's (#4086)
  copies of `InitUnknownRenderingSubsystem`, `CStencilShadows__Process` and `RenderStencilShadows` said `void`, where
  the definitions return `bool`. They're now StencilShadows.h's `bool` declarations (StencilShadows.h:8, 11-12), and
  Game.cpp:219 and 497 and Main.cpp:636 call them the same way.
- **An argument's or return's type.** CUserTracksStuff's seven copies had `CreateDecoder(unsigned int)` and
  `void InitializeUtrax()`. The home, Audio/AEUserRadioTrackManager.h (hom), has the definition's `Int32` and `bool`
  (AEUserRadioTrackManager.h:86, 88; AEUserRadioTrackManager.cpp:248, 263). Pad.cpp's `void CapturePad(UInt32)` is
  osw.h's `int CapturePad(unsigned int padID);` (osw.h:46; osw, #4084), whose result is unused.
- **PC's text type.** Stand-ins taking Android's `GxtChar *` go once text.h, messages.h or hud.h is in, which take
  PC's `char *`, with the caller's local or a cast following (sti, #4078). zones.cpp's GetTranslatedName casts `Get`'s
  `char *` to its matched `GxtChar *` return.

**A difference the caller's code can see** needs the caller changed too. Pad.cpp's copy was `void
DInput_InitMouseDevice(bool8)`, where the definition takes `bool` (osw.cpp:1639). With osw.h's `long
DInput_InitMouseDevice(bool exclusive);` (osw.h:45) and Pad.cpp's `bool8 bExclusive` locals, the `bool8` argument costs
a conversion, and `CMousePointerStateHelper::GetMouseSetUp` is 4 bytes longer. With both locals `bool` (Pad.cpp:266-269
in GetMouseSetUp, 311-314 in `CPad::UpdateMouse`) the bytes are the same. Pad.cpp's `bool isCurrentModeFullscreen()`
copy also became the definition's `RwUInt8` (osw.h:41) with the same bytes.

The old copies' alias rows go unused, and hom, osw and xpr left them in place: config/aliases/Game/Core/Pad.csv's
`?CapturePad@@YAXI@Z`, `?DInput_InitMouseDevice@@YAXE@Z` and `?isCurrentModeFullscreen@@YA_NXZ` (Pad.csv:6, 13, 37),
and Game.csv's `?InitUnknownRenderingSubsystem@@YAXXZ` and `?CStencilShadows__Process@@YAXABVCVector@@@Z` (Game.csv:79,
10). A function declared only as a `friend` needs a declaration at namespace scope in its home as well: xpr gave
RpAnimBlend.h `RpAnimBlendClumpGetMainAssociation` and `...GetMainPartialAssociation` (RpAnimBlend.h:39-41), which had
been declared only as friends of CAnimBlendClumpData.

A difference the call's own bytes depend on is another matter; see
[11-24-1405 (stand-ins)](2026-11-24-1405-a-stand-in-can-carry-a-signature-the-bytes-need-that-its-home-lacks-so-compare-the-calls-pushes-and-this-with-the-homes-declaration-before-replacing-it.md).
