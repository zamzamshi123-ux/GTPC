# 2026-11-18: Game/Animation states its intent (#3107)

**Done:** Game/Animation's bare numbers that Android names became the names (#3107, part of #3105):
AnimBlendUpdate.cpp and RpAnimBlendClump.cpp test and set the frame flags as `ANIMFRAME_*` (AnimBlendClumpData.h
already had them), CutsceneMgr_overlay.cpp compares the fade status with `DARK_SCREEN`, and AnimManager.cpp's
`GetFirstAssocGroup` loops to and returns `ANIM_NUM_ASSOCGROUPS`. The other nine files were checked and have nothing
Android names (where they keep a number, Android does too).

**Learned:** `ANIM_NUM_ASSOCGROUPS` as one more enumerator of AnimManager.h's `AssocGroupId` moves the count-fragile
AllocateDefaultTasks (5f8180: 9 bytes off at 5f8467), so it's a local `#define ... ((AssocGroupId)118)` in
AnimManager.cpp, the form Events.cpp already uses for Android's missing anim IDs. A `#define` in a header costs no
symbol; an enumerator does.

**Decided:** names only from Android's text, each checked by value against our headers before it went in.
