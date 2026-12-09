# A pool member a precompiled inline uses is instantiated in the `.pch` made through a header name, and its callers stop waiting where the original's wait

Family: order

**Symptom:** a unit's functions that call a class template's member (CPool<CEntryExit>::GetSlot) come out in their
place in our object, where the original holds them to the second pass with the unit's other template callers.
savegame_overlay.cpp (tpl, #3750, on nam's #3884): CRadar::Load and CEntryExitManager::Load in the first pass, the
original's 5d53c0 and 5d55c0 among TheScripts' and IplStore's held functions. The original's objects show it as well:
entryexits.cpp's end-of-pass batch of CPool<CEntryExit> copies (43edc0 to 43eeb0) has GetSlot (43ee20) in it, with
GetEntryExit's copy right after (43ef00); ColStore.cpp's batch (410550 to 410610) has GetSlot<ColDef> (410570), with
IsValidSlot's copy after (410660). Our entryexits.cpp emits no GetSlot, and our ColStore.cpp emits it near the top.

**Why:** entryexits.h's `GetEntryExit` and ColStore.h's `IsValidSlot` are inlines of the precompiled header that call
the pool's GetSlot. The `/Yc` compile writes IL for every inline body, called or not, so it instantiates the member
there, and the instance comes after everything in the header. A `/Yu` unit gets it once its own IL has caught up with
the whole header's (docs/symptoms/2026-11-23-0222-*): a function calling the member before that waits for the end of the
unit, one after it doesn't. With no precompiled inline using the member, it's instantiated in the unit and compiled at
the end, so every caller waits, which is what the original shows. Measured:

- `GetEntryExit` only declared in entryexits.h: savegame_overlay.cpp 2 of 77 to 0 (and only GetEntryExit's reference
  differs). Moving entryexits.h last in the list, GetSlot in-class, Pools.h and cover.h added: no change.
- Scratch `/Yc` + `/Yu` pair (a pool template, a class with an inline calling GetSlot, a unit of one-line functions):
  the instance comes out after the 9th function, and a caller after it is in place; 20 small classes *after* the inline
  in the header put it past the unit's 30 functions, and the caller waits. A caller before the instance waits for the
  end of the unit even once the instance is out. A caller of the precompiled inline itself waits too, and the inline's
  copy comes out after the held functions, as GetEntryExit's and IsValidSlot's do in the original.
- The game with classes of one inline function at the end of the precompiled header: 300 and 700 leave
  savegame_overlay.cpp's two, 1,200 and 2,000 give 0. With 1,200 the whole game changes only there, in ColStore.cpp
  (3 to 2, LoadCollision) and in Sprite.cpp (0 to 1, RenderOneXLUSprite2D, which calls no template): 815 functions
  out of place, where nam's tree has 817.

- Made with `/Yc` and no name, from a unit that stops at `#pragma hdrstop`, the precompiled header doesn't have the
  instances: in the scratch pair the instance comes at the unit's end and every caller waits, whether the unit uses
  the header by `/Yu` of its name or not. Accessors and `.bss` come out as before. In the game, savegame_overlay.cpp 2
  to 0 and ColStore.cpp 3 to 2, nothing else, and no function's bytes change, though every unit's symbols are 18 lower
  (the instances' symbols were the `.pch`'s).

**What it means for the original:** its precompiled header was made through `#pragma hdrstop` (or anything else that
leaves the instances out), not `/Yc` of a header name: its CPool<CEntryExit>, CPool<ColDef> and CPool<TxdDef> GetSlot
copies are in entryexits.cpp's, ColStore.cpp's and streaming.cpp's end-of-pass batches (43ee20, 410570, 4081d0),
where a `.pch` instance would leave them out or put them first.

**Try:** for a held function the original has in place, or one in place that the original holds, check whether it calls
a template member that an inline of the precompiled header also uses. A pad at the end of the precompiled header
isolates the effect, as nothing but the template instances comes after it; it's a measurement, not a fix. A change in
how the `.pch` is made that moves every unit's symbol numbers by the same amount is paid once, in the precompiled
header, with backed declarations, and at the place the symbols left: the end of the `.pch`. tpl's first payment
(loadingscreen.h's, weather.h's and tag.h's from Android's headers) gave every unit its 18 back, but 11 of it sat ahead
of loadingscreen.h's sprite2d.h, whose `TempBufferRenderIndexList` is StencilShadows.cpp's 710d50's key, and 710d50
differed. With 4 ahead of it (weather.h) and 14 after it (loadingscreen.h's, Android's `Pump` among them) it matches
(hdr, journal 2026-11-23-1130-hdr-*).
