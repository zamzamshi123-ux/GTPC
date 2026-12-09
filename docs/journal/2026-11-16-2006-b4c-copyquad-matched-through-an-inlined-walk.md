# 2026-11-16: rwD3D9RasterCopyQuad matched through an inlined walk (b4c)

**Done:** a short pass at four small drafts (4c8e60, 4caae0, 5dad00, 4c4570), read with registers and esp slots
masked first. rwD3D9RasterCopyQuad (4caae0, d3d9raster.c, game cl 13) MATCHED: both top-raster walks go through an
invented inlined static, `sub_4caae0_inline`, that walks its own parameter (FAKEMATCH #2892). Its draft notes are
replaced by the tag's comment.

**Learned:**
- The SDK's d3d9raster.obj is NOT this function's bytes: it's a VC6 build with a stack convention (the exe's takes the
  raster in eax), copies the target before testing it like our old draft, and is 76 masked instructions off. The file
  stays under the game's flags.
- An inlined function's parameter is a variable when copy propagation runs, where a global's load isn't, so the
  rotated loop's entry test moves onto the global's register only through the helper (symptom
  2026-11-16-2006-an-inlined-parameter-is-a-variable-for-copy-propagation). A helper that walks a copy of its parameter,
  or an inline that just returns the global, compiles like the plain text.
- The lever did nothing for the others: 4c4570's tables passed to an inlined search, or through a pass-through inline,
  still fold the first NULL test (53 masked instructions by a sequence diff with registers and esp slots masked); 4c8e60's assoc test through a pass-through
  inline (as the compared value, a pFrame copy, or a NULL-test inline) keeps `test eax, eax` (8 masked); 5dad00's v1-v3
  through a pass-through inline keep one induction pointer (39 masked).

**Next:** 4c8e60's zero range (ebp from the assoc test to the clone test) and first-loop slots, 5dad00's three
induction pointers and 4c4570's folded first tests are unchanged; their draft comments still hold.
