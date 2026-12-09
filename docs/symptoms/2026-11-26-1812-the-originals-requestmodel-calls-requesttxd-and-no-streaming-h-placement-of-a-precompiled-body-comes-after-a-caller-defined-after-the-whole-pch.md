# The original's RequestModel calls RequestTxd, and no Streaming.h placement of a precompiled body comes after a caller defined after the whole .pch

Family: calls

**Symptom:** a header inline's copy sits among its header's precompiled copies in the original, so its body was in
the header. But wherever the body goes in the header, a caller in the unit inlines it where the original calls the copy.
`CStreaming::RequestTxd` (407100) is the case. Its copy comes between SetCdImage (4070f0) and RequestAnimations
(407120), in Streaming.h's class order. The original's `CStreaming::RequestModel` (4087e0) calls 407100 twice, at
408910 and 408952, and nothing else refers to 407100. It inlines RequestAnimations, at 40892d. Our RequestModel calls
both at main's streaming.cpp:751 and :760, and RequestAnimations at :754.

**Try:** know which placements have been measured (mbo, #4201's pass, on cf116a52a and 846dd96e5).
- **In the class** (biu, pch2): RequestModel (4087e0) is 119 bytes off. cl inlines the precompiled body.
- **After the class, at the end of Streaming.h:** 4087e0 is 119 bytes off, and Stats' 55a780 (3 bytes) and PedGroup's
  5f8180 (9 bytes) break as well. RequestModel is defined in streaming.cpp, after the whole `.pch`, so no placement in
  the header comes after its caller.
- **`#pragma inline_recursion(on)`** ahead of RequestModel, with the body in the `.cpp`: still a call, and still
  matching. So it isn't that pragma.
- **A plain non-inline body in streaming.cpp**, ahead of EmptyStreamingFunction1, gives the same bytes and link7 42 in
  30 (own functions 11737). It wasn't landed: it would hide that the body is an inline kept out of its header.
- **No `/Yu`** (pch2, #3258): an empty or missing `/Yu` gives the bytes with a Streaming.h body, but it breaks
  streaming.cpp's `.bss`. So Streaming.h was precompiled.

So RequestTxd's `inline` body stays in streaming.cpp, tagged `// FAKEMATCH (#4199)` as an inline outside its own
header that the bytes block (main's streaming.cpp:153-158; the declaration and its note are main's Streaming.h:211-213).
#4157 (r4g) had left it untagged, and mbo opened #4199 for it. Two leads are on #4199:
- the body in a header that streaming.cpp parses itself, after the `.pch`. It would have its own `ex` record at a small
  offset, and its copy would interleave with the precompiled ones, as the original's 407140, 407340 and 407350 do;
- an inliner condition we don't reproduce.

The maintainer may also rule the form accepted and close #4199.

Kit: zsrv's scratch `~/.cache/gtasa-pc/fm/mbo/kit` (xref.py, the E8/E9 and absolute-dword scan; objord.py; mv.py) and
`fm/mbo/trials/` (c2-afterclass.patch, e5-noninline-before-empty1.patch).

**Update (rtx, 2026-11-26):** the inliner condition is compile order. A callee already compiled is scored on its cost
(RequestTxd: early 14, a call), one not yet compiled is always inlined, and in RequestModel's call cycle the first
precompiled partner it references is held and inlined. The original's copies say both RequestTxd and
RequestAnimations were compiled before RequestModel, as own text: see
[11-27-0447](2026-11-27-0447-cl-13-scores-an-already-compiled-callee-on-its-cost-and-always-inlines-one-not-yet-compiled-so-in-a-call-cycle-compile-order-decides-requesttxds-call.md).
