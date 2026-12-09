# 2026-11-23: def, the repeated pairs' one home each (#3906)

The third part of #3906. The inventory is in 2026-11-23-0631-def-one-home-for-the-repeated-defines.md.

**Done:**
- `MI_GANG_SMOKE` and `MI_GANG_DRINK` -> ModelIndices.h, each right after the variable it names (`miCjCiggy`,
  `miCjBearBottle`, whose declarations already say they're Android's MI_GANG_SMOKE and MI_GANG_DRINK). The copies were
  in PedGroup.cpp and TaskGangs.cpp. Android declares these as the variables themselves (its ModelIndices.h:156-157).
  PedGroup.cpp holds the count-fragile 5f8180, but a macro takes no symbol number and no include changed.
- `LINE_IS_EMPTY_OR_COMMENT` -> FileLoader.h, as CFileLoader::LoadLine's lines are what it tests. The copies were in
  IplStore.cpp and FileLoader_overlay.cpp, both of which already read FileLoader.h.
- `FX_DIV256` -> fxInterp.h. The copies were in fxInterp.cpp and fxSystem.cpp, both of which already read it.
- `TRUE`: win/event.cpp's `#ifndef TRUE / #define TRUE 1` is gone. It never took effect: rwplcore.h (through
  skeleton.h's rwcore.h) defines TRUE as `!FALSE` first, which has the same value.

**Left local, and why:**
- `CLAMP`: Camera.cpp's and Transmission.cpp's bodies differ, and so do Android's two.
- `REPLAY_MODE_PLAYBACK`: streaming.cpp declares a CReplay of its own, so it can't read replay.h. That would also cost
  the count-fragile 4087e0 its window.
- `CDSTREAM_STATUS_READING` and `_QUEUED`: there's no cdstream header. streaming.cpp declares the CdStream functions
  itself, as Android's does, and Android defines the codes in both files too. A new header would be an include for streaming.cpp,
  whose 4087e0 is count-fragile (count-windows.py counts an include as one symbol).
- jpeglib.h's `TRUE`: it's libjpeg's own guarded definition, in the library's header.
