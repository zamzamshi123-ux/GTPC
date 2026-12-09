# A precompiled inline is expanded into a recursive caller where the same body read as text is not

Family: calls

**Symptom:** an inline that calls back into its caller (`RequestTxd(index, flags)` is
`CStreaming::RequestModel(index + RESOURCE_ID_TXD, flags)`, and RequestModel calls it) is expanded in place where the
original calls its out-of-line copy (407100). Only when the body sits in a header the unit precompiles: the same text
in the `.cpp` is left as a call, and so is the header body when the unit is built without the precompiled header.
Seen in CStreaming::RequestModel (4087e0), FAKEMATCH #3258 (streaming.cpp:153, Streaming.h:319).

**Try:** hdr (#4131, 2026-11-25) measured the three builds:

- body in Streaming.h, built `/Yu` (Streaming.h is in precompiled.h): RequestModel differs, RequestTxd expanded;
- body in Streaming.h, built with `GTASA_PCH=0`: streaming.cpp 0 failed;
- body in streaming.cpp (main's form), `/Yu`: 0 failed.

A logging compile with the header force-included as text gives the inliner's `go=0` for the call in both placements,
with the same numbers (early 14, weighted 140 and 524, flags 18ea). So cl's verdict on the text is "don't expand", and
what expands it under `/Yu` comes with the precompiled record: hdr's reading is that a precompiled body skips the check
that refuses to expand a callee into a function it calls back. That is one more way a precompiled inline differs from
the same text (compare the emission order,
[11-25-1428](2026-11-25-1428-a-precompiled-inline-holds-its-caller-when-its-offset-in-the-creators-il-is-past-the-callers-offset-in-the-units.md)).

So a body that cl expands only when it's precompiled can't have been in the original's precompiled text if the
original calls it. hdr's lead was that the original built streaming.cpp without Streaming.h precompiled, like pchm's
units ([11-25-0139](2026-11-25-0139-seventeen-units-come-out-in-the-originals-order-only-with-yu-of-an-empty-precompiled-header-so-they-look-built-outside-the-games-header.md)).
pch2 (2026-11-25, no PR; scratch `~/.cache/gtasa-pc/fm/pch2/`, pchm's per-function and per-symbol comparison with
`link7.py --compare`) rejected it: with the body in Streaming.h and streaming.cpp built with no `/Yu`, an empty one or
the game's header minus Streaming.h, every function is main's, but six CStreaming statics (`ms_streamingBufferSize`,
`ms_pStreamingBuffer`, `ms_numModelsRequested`, `ms_aInfoForModel`, `ms_disableStreaming`, `ms_pArrayBase`) move after
`CurrentGangMemberToLoad` in `.bss`. The unedited streaming.cpp does the same under an empty `/Yu`, so it's the setting.
Streaming.h's precompiled inlines number those statics early, so the original had Streaming.h precompiled, and
RequestTxd's body was outside its precompiled text: in streaming.cpp, as main has it, or in a header read after the
precompiled part. Where C2 skips the recursion check for a precompiled body hasn't been traced.

The rule: if a unit's `.bss` order needs a header precompiled, an inline the original called out of line can't have
lived in that header's precompiled text.

**Issues:** #3258 stays open: its placement half is now backed (pch2, #3258's comment), its names half has no
evidence either way.

**Update (rtx, 2026-11-26):** there is no recursion check to skip. A precompiled partner in RequestModel's call cycle
is held to the unit's end and compiled after RequestModel, so it is inlined at cost 0, while a callee compiled first
is scored on its cost: see
[11-27-0447](2026-11-27-0447-cl-13-scores-an-already-compiled-callee-on-its-cost-and-always-inlines-one-not-yet-compiled-so-in-a-call-cycle-compile-order-decides-requesttxds-call.md).
