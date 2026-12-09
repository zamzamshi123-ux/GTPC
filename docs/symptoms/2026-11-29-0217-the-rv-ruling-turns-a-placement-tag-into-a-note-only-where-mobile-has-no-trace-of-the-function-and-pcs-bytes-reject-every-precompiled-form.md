# The RV ruling turns a placement tag into a note only where mobile has no trace of the function and PC's bytes reject every precompiled form

Family: calls

**Symptom:** a function's body sits somewhere the placement rules don't allow (an inline in its class's `.cpp` rather
than in the class, say) and carries a FAKEMATCH tag for that alone, while its bytes match. CStreaming::RequestTxd's body
in streaming.cpp was the case: tagged `FAKEMATCH (#4199)` under the 11-24 placement rule, though cl's output was the
original's.

**Try:** check whether the maintainer's RV ruling (#3296
[7212981592](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7212981592), 2026-11-27 07:57Z: where mobile can't tell two forms apart and
PC's bytes accept only one, PC's form is the original's, with an (RV) note) applies, which needs both halves. fmx
(#4340, closing #4199) found it did for RequestTxd:

- **mobile can't tell:** libGTASA (armv7 and arm64) has no DIE, symbol or string for RequestTxd, and Android's text has
  no RequestTxd, as mobile streams no txds (aud135 found RequestModel in both as a control);
- **PC accepts one form:** with Streaming.h precompiled, a body in the class or after it is inlined into RequestModel
  (4087e0, 119 bytes off) where the original calls 407100, and streaming.cpp's `.bss` needs Streaming.h precompiled
  ([rtx's file](2026-11-27-0447-cl-13-scores-an-already-compiled-callee-on-its-cost-and-always-inlines-one-not-yet-compiled-so-in-a-call-cycle-compile-order-decides-requesttxds-call.md)).

So the tag became a note (now src/Game/Renderer/streaming.cpp:98-107), and #4340 also moved the body ahead of
EmptyStreamingFunction1 under the 12:43Z layout ruling, its copy ahead of Empty1-3 as the original's 407100 < 407140
(census 323 → 322). Since #4345 defined the stubs among the include lines, the body stays after them: among them it
reverses SetCdImage → RequestTxd (aud137's t3). aud135
(#3750 [7244619573](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7244619573), #4199
[7244619825](https://github.com/Almamu/gtasa-pc-matching/issues/4199#issuecomment-7244619825)) found it sound.

**Its limits,** from aud135's audit and fmx's survey of the 23 open FAKEMATCH and cleanup issues
(zsrv's scratch `fm/fmx-result.txt`):

- **"Two forms" means the two homes #3045 allows**, the class's own header or its `.cpp`. The bytes prove "not
  precompiled", not "streaming.cpp": rtx's own header as the last include gives the same bytes, but that's an inline in
  another header, which the 11-24 ruling still tags. RV picks among permitted forms only.
- **Where mobile has the function, RV doesn't apply.** RequestAnimations has a DIE in Streaming.h's class (libGTASA's
  Streaming.h:383, Android's :235), so a streaming.cpp body for it isn't an RV form, besides its 13 inlining callers
  needing the body
  ([the held-partner file](2026-11-29-0217-cl-13-holds-the-first-precompiled-call-cycle-partner-a-function-references-so-a-held-partners-copy-says-which-reference-came-first-and-requestanimations-needs-an-invented-one.md)).
  #4010's COLMISSION pair is the same: libGTASA's columns read COLMISSIONTUBE, so mobile can tell.
- **RV adds no plainness.** It restates class U (2026-11-20), which the 11-24 pass already weighed against every kept
  body-level tag (pads, probes, dead blocks, volatiles, invented helpers, gotos). #2686's goto to another case's break is
  a form that only shapes code, and stays tagged. Of the 23 issues, only #4199 had a placement rule as its blocker, so
  only it changed.

aud135 asked the maintainer to answer #3296's q2 (this very form) as accepted, and not to treat RV as a general lever
for placing bodies. It's a ruling-class call each time: write down both halves, with the DWARF dumps searched.
