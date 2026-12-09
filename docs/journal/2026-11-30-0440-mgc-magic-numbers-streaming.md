# 2026-11-30: (mgc) magic numbers: streaming (#4494, part of #4452)

## Done

- `Renderer/Streaming.h`: `NUM_STREAMING_CHANNELS` (2) and `NUM_STREAMING_CHANNEL_MODELS` (16, a channel's
  `currentLoading` / `bufferOffset`), used by the arrays and streaming.cpp's loops. streaming.cpp's three `26316`s
  are `NUM_RESOURCE_IDS`, which was already there.
- `IOP/cdstream/CdStream.h`: `CDSTREAM_SECTOR_SIZE`, `CDSTREAM_IMAGE_SHIFT` and `CDSTREAM_SECTOR_MASK` move there from
  eecdstream_osw.cpp. streaming.cpp's sector sizes and its directory entries' position mask and image shift use them,
  and so does FileLoader's image and buffer sizing.
- `Core/World.h`: `NUM_SECTORS_X/Y` (120), `NUM_LOD_SECTORS_X/Y` (30) and `NUM_REPEAT_SECTORS_X/Y` (16). These are for
  CWorld's arrays (World.h and World.cpp), GetSector, GetRepeatSector and GetLodPtrList, and for streaming.cpp's sector
  clamps and sector loops.

About 84 literals.

## Decided

- streaming.cpp's written-out `CMaths::Floor(x / 50.0f + 60.0f)` and `x / 200.0f + 15.0f` stay as they are, not
  SECTOR_FROM_COORD / WORLD_TO_LOD_SECTOR. World.h says those macros' brackets are scheduler nodes, so swapping them in
  could move code. Only the clamps' 119 and 29 are named.
- The gang loops' `10` and the ped and car group `29` are left for the population subsystem.
