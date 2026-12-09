# 2026-11-30: (manim) magic numbers: the animation system (#4583, part of #4452)

## Done

- `Animation/AnimManager.h`: `NUM_ANIMATIONS` (2500), `NUM_ANIM_BLOCKS` (180), `NUM_ANIM_ASSOC_DEFINITIONS` (145) for
  CAnimManager's three tables (and Shutdown's loop, AddAnimAssocDefinition's check, AnimManagerData.cpp's definitions);
  the name lengths `ANIM_NAME_LENGTH` (24, an .ifp file's block, animation and node names, and animgrp.dat's names),
  `ANIM_BLOCK_NAME_LENGTH` and `ANIM_GROUP_NAME_LENGTH` (16), `ANIM_UNCOMPRESSED_NAME_LENGTH` (32, LoadAnimFile's list);
  BlendAnimation's `ANIM_BLEND_OUT_MIN_DELTA` (0.05).
- `Animation/AnimManager.cpp`: the old format's INFO block buffer `IFF_INFO_BLOCK_MAX_SIZE` (256), next to the file's own
  IFFBlockHeader; the block's name after its count is `blockData + sizeof(int32)`.
- `Animation/AnimBlendAssociation.h`: UpdateTime's `ANIM_FINISHED_BLEND_OUT_DELTA` (4.0).
- `Animation/AnimBlendClumpData.h`: `ANIM_BLEND_ALIGNMENT` (64), the frame and node arrays' cache-line alignment;
  SetExtract3dVelocity's 0x10 is the header's own `ANIMFRAME_VELOCITY_EXTRACTION_3D`.
- `Animation/AnimBlendSequence.h`: `COMPRESSED_KEYFRAME_TIME_SCALE` (60) and `COMPRESSED_ANIM_TRANSLATION_SCALE` (1024).
- `Animation/AnimBlendUpdate.cpp`: `MAX_BLENDED_ANIMATIONS` (12), AnimBlendUpdateData's node arrays (the 11 is
  `MAX_BLENDED_ANIMATIONS - 1`, the NULL at the end).
- `Animation/MemoryHeap.h`: `HEAP_BLOCK_ALIGNMENT` (16) and its shift (4), `NUM_COMMON_SIZES` (64), `MAX_COMMON_SIZE`
  (their product, 1024), `HEAP_END_FREE_BLOCK_SIZE` (0x7fffffff), `HEAP_NUM_MEM_IDS` (20, IntegrityCheck's totals),
  `HEAP_MAP_LINE_LENGTH` (64, ParseHeap's line), `HEAP_RESTRICTED_MOVE_MAX_GROWTH` (1.25).
- `Animation/RpAnimBlend.h`: `MAX_SKIN_BONE_POSITIONS` (64), RpAnimBlendClumpInitSkinned's table.
- AnimBlendAssocGroup.cpp's case fold `-= 32` is `-= 'a' - 'A'`.

About 75 literals. Cutscenes (CutsceneMgr*) and ModelInfo are separate PRs under #4583.

## Decided

- Android and libGTASA's DWARF have all of these as literals (the DWARF's MAX_MEM_ID is mobile's 32, not this 20), so
  every new name is ours, marked `// real name unknown`.
- Left: the quaternions' `v[3]` (w), AnimBlendUpdate's pelvis height tuning (0.8/0.4/2.5), the IFF tags' `strncmp(..., 4)`
  and ParseHeap's `str[16]` / 8-character line header (the format's own length).
- Left for a later PR: AnimManagerData.cpp's 600 descriptor flags (Android's hex; `ABA_FLAG_*` ORs would make every row
  three to five names long), and its definitions' model id 7 (`MODEL_MALE01`, which needs ModelIds.h in that unit).
