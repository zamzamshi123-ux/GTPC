# 2026-12-04: (num6) FileLoader.cpp's, TexturePool.cpp's, AEStreamingChannel.cpp's and others' numbers (#4452)

The first of the long tail: files with no #4452 note, highest counts first.

## Done

- FileLoader.cpp: ColModel.h's `COL_FILE_TAG_COLL/COL2/COL3` (and a new `COL_FILE_TAG_COL4`, invented like the
  others), `COL_FILE_NAME_LENGTH` and `COL_FILE_HEADER_SIZE` for LoadCollisionFile's record header; a comment for the
  name suffixes, the collision sizes explained at their uses, and the tolerances.
- TexturePool.cpp: the pools' sizes named in the file, next to the pools (`MAX_TEXTURE_POOLS`, `TEXTURE_POOL_MIN_SIZE`,
  `TEXTURE_POOL_MAX_SIZE`, `NUM_INDEX_BUFFER_POOLS`, `INDEX_BUFFER_POOL_STEP`, `D3D_POOL_INITIAL_CAPACITY`; invented).
- AEStreamingChannel.h: PC's DirectSound buffer, `STREAM_SLOT_SIZE`, `STREAM_NUM_SLOTS` and `STREAM_FADE_TIME`
  (invented: Android's OpenAL queue has other sizes), for m_ReadBuffer, the buffer, its slots and the fades; a comment
  for the wave format and the rest.
- A comment after the includes of loadingscreen.cpp, zones.cpp and garages.cpp.

## Decided

- `#define`s and existing names only, no new includes. Same bytes.
- `while (size > 8)` and 393216.0f keep their literals, with a comment: `sizeof(ColTag)` would make the int compare
  unsigned, and the float is STREAM_SLOT_SIZE written as one.

`tools/bare-literals.py --per-file`: FileLoader.cpp 35 → 23, TexturePool.cpp 29 → 6, AEStreamingChannel.cpp 31 → 20;
loadingscreen.cpp 35, zones.cpp 30 and garages.cpp 28 are covered by block comments, which the scan doesn't see.
