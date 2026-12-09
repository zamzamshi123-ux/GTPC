# 2026-11-17: dec12, GenerateRoadBlocks (4629e0): libGTASA's rows around the outer else (notes only)

**Done.** `CRoadBlocks::GenerateRoadBlocks` (4629e0) is unchanged (74 masked). Camera.cpp's four stubs were skipped (cam8's
live claim on #2909), as were the drafts with live claims (457410, 4c8e60, 5dad00, 6513a0, 81f360); 759790 was claimed again
(r759c) four minutes after its release.

**Learned.**
- libGTASA's armeabi-v7a rows: the three `InOrOut[ListNode] = false` are 287:26, 292:25 and 297:24 (five lines apart and a
  column less per nesting level, as Android's text has them), and `Int32 ScriptRoadBlock = ...` is 304:26 (indent 1).
  Lines 298-303 can't hold a braced four-line outer `else` after the three closing braces, so the original's store is a
  brace-less `else` there or the inverted test's first arm at the top, whose five lines fit 164-168 exactly (the outer
  test is 163, `if (!bGenerateDynamicRoadBlocks)` 169). The store has line 0.
- Both of those forms give the draft's bytes, as do the outer test's result in a bool local tested again after the
  block and the inverted arm leaving by `goto` to a label at the script road block.

**Next.** The requirement stays the one in the draft's (x3/rb1) notes: a block holding only a `jmp` to the chain's head
right after the Width arm before the late layout pass. Nothing found in the text makes one.
