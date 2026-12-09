# 2026-11-20: fmrn, the vertex-pointer, pick-up and plant-flag tags (#2826, #3090, #3489)

**Done:** 19 tags under three R/N issues go: #2826's 17 and #3090's one (both issues close), and #3489's PlantsMgr
site.

- **#2826, U (Sprite.cpp, 8 tags).** Both CSprite::Set4Vertices2D (70e1c0, 70e2d0) set `pv` again for each vertex
  where Android steps it with `pv++;`. Spliced into Android's Sprite.cpp under r15c (line-diff `--keep`, then dwcmp
  `--loclists --inlined --scopes`), our text and Android's both give libGTASA's 74 and 72 instructions, and dwcmp
  says OK for both. The step lines have no rows, because clang folds the step into the store offsets. So libGTASA
  can't tell the two apart, and cl rejects every other plain form the issue lists. That's class U.
- **#2826, P1 (StencilShadows.cpp, 9 tags).** sub_710d50's `pBase` and its per-vertex `pVertices = &pBase[n];`.
  Mobile has no stencil shadows: no StencilShadows.cpp in Android's source and no symbol in libGTASA. The form is
  plain C, and the other forms measured differ (one pointer: 326 bytes; a CVector array in a loop: 804).
- **#3090, U (pickups.cpp).** CPickup::Update's nested distance test. r3 compiled Android's pickups.cpp under r15c
  with the `&&`, with the plain arm nested, and with both arms nested: all three give the same merged block at
  line 0. cl rejects the `&&` and about 1,700 other forms.
- **#3489, libGTASA's form (PC_PlantsMgr.cpp).** CPlantMgr::SetPlantFriendlyFlagInAtomicMI (5db650) loses the
  invented `int16 numTris`. The count goes straight into libGTASA's `const int32 count`, and the zero test reads the
  member. Same bytes. The zero test is a statement PC's asm executes (S1), where mobile's revision has none: the
  splice's one hunk is the for's columns on 1853, which Android's text, without the test, gives.

**Gates:** see the pull request.
