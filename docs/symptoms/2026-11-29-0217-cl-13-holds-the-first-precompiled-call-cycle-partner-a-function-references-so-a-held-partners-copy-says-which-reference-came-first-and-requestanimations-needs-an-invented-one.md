# cl 13 holds the first precompiled call-cycle partner a function references, so a held partner's copy says which reference came first, and RequestAnimations needs an invented one

Family: calls

**Symptom:** a small precompiled wrapper's copy comes out at the end of pass 1, among the held functions, though the
original has it in the head run. CStreaming::RequestAnimations (src/Game/Renderer/Streaming.h:223,
`{ RequestModel(index + RESOURCE_ID_IFP, flags); }`) is at 40c180 in ours, next to the held Remove* wrappers, and at
407120 in the original, between RequestTxd (407100) and EmptyStreamingFunction1 (407140). It's the 19.7 KB anchor of
[the image file](2026-11-29-0217-link-7-image-bytes-follow-the-copy-each-objects-shift-starts-from-not-the-count-of-copies-so-rank-by-anchor-and-charge-refused-functions-to-the-callee.md).

**Try:** read rtx's cycle rule
([11-27-0447](2026-11-27-0447-cl-13-scores-an-already-compiled-callee-on-its-cost-and-always-inlines-one-not-yet-compiled-so-in-a-call-cycle-compile-order-decides-requesttxds-call.md))
from the held partner's side. In a call cycle with precompiled partners, cl holds exactly one of them to the unit's
end: the **first one the cycle's own function references**, and never an own record. rqa (#3750
[7247526600](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7247526600); zsrv's scratch
`fm/rqa/kit/`) checked it on main fdd568c3a:

- hld5's sim.py on rqa's il-dump (the /O2 `.pch` 050705fc0f440dfa) has RequestAnimations held **F** on RequestModel,
  its `.pch` key 50,158 (0xc3ee) against RequestModel's own key 151,806. It reaches no precompiled body, so it isn't P.
- RequestModel (src/Game/Renderer/streaming.cpp:727) references RequestTxd first (:764) and RequestAnimations second
  (:767). RequestTxd's body is the unit's own text (:107, the (RV) form of #4340), so it can't be held, and the first
  precompiled partner is RequestAnimations.
- `if (0) RequestIpl(index, flags);` at RequestModel's **top** makes RequestIpl the first partner: RequestIpl is held
  (#229 in streaming.obj's compile order) and RequestAnimations goes to the head run (#72, after SetCdImage). The same line at
  RequestModel's **end** leaves RequestAnimations held and sends RequestIpl to the head.

So the held partner is decided by reference order, not by the `.pch`'s. rqb found it's the reference that holds, not the
call (#4349): any precompiled cycle partner works (RequestScript too), the arguments don't matter, and a bare
`(void)&RequestIpl;` does the same.

**The evidence contradicts itself.** The original's copies (SetCdImage 4070f0, RequestTxd 407100, RequestAnimations
407120) say RequestAnimations was compiled before RequestModel and wasn't held, as RequestTxd. rqa found no text form
that gives that:

- in the class (libGTASA's armv7 DIE 0x4750a3, a specification at libGTASA's Streaming.h:383; Android's Streaming.h:235;
  main's form) or after it: precompiled, so held;
- a body in streaming.cpp, the RV form RequestTxd uses: nothing in the exe calls 407120, so all 13 other calling units
  inline it and need the body in a shared header, and mobile can tell the forms apart, so RV doesn't apply
  ([the RV file](2026-11-29-0217-the-rv-ruling-turns-a-placement-tag-into-a-note-only-where-mobile-has-no-trace-of-the-function-and-pcs-bytes-reject-every-precompiled-form.md));
- a definition order with RequestModel ahead of key 50,158: the own IL up to the end of the include run is already
  134,761;
- streaming.cpp under the empty `.pch` (#4346's mechanism): RequestAnimations comes out in the head run, but six
  statics (ms_streamingBufferSize, ms_pStreamingBuffer, ms_numModelsRequested, ms_aInfoForModel, ms_disableStreaming,
  ms_pArrayBase) move after CurrentGangMemberToLoad in `.bss`, as their accessors in Streaming.h number them early as
  text (pch2, #3258).

The `.bss` needs Streaming.h precompiled, the copy order needs RequestAnimations as own text, and its callers need it in
a shared header.

**The tagged form.** The dead reference keeps every existing COMDAT of streaming.obj the same. The one object change is
an extra RequestIpl COMDAT, and LINK drops it for IplStore's copy (404540), so the held partner leaves no trace in the
image. That also means the image can't say which partner, if any, the original held. Measured: LINK 7 image 89,953 →
70,504, streaming.obj 20,254 → 1,530, RequestModel (4087e0) matching at all 64 count-window shifts. It's an invented hold
construct, #4323's class under the 12:43Z ruling, and the user accepted it as FAKEMATCH (#3750
[7248035897](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7248035897), 00:19Z), under cleanup
issue #4349. It's on main since #4356 (see below).

**Landed, and what holds** (rqb, #4356, merged 03:10Z; #3750
[7249905968](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7249905968); zsrv's scratch
`fm/rqb/s`, uc.py compiles of streaming.cpp). The tag is at src/Game/Renderer/streaming.cpp:730, at RequestModel's
top. It's a **reference** that picks the held partner, not a call:

```cpp
void CStreaming::RequestModel(int32 index, int32 flags)
{
    (void)&RequestIpl;   // vaddr: RequestAnimations #228 -> #72 in streaming.obj's order, RequestIpl #229
```

`RequestIpl(0, 0)` and `if (0) RequestScript(index, flags);` (vscr) do the same, so the arguments and which
precompiled partner don't matter. imp2's G6 says the same of the `.pch` hold in general: any reference to a
precompiled body counts, an address too
([the generated-member file](2026-11-29-0628-a-compiler-generated-member-is-written-after-the-declaration-holding-its-first-user-h-is-one-helper-per-unit-and-a-call-to-a-held-inline-holds-its-caller-even-uninlined.md)).
#4356 kept #4323's `if (0)` dead-call form, as it reads as a dead call. pth3's small black boxes (u4/u5, a cycle
partner with an own ReqM) didn't reproduce "the first partner is held", so the rule is so far seen only in
streaming.obj.

- **Value:** LINK 7 image 83,250 → 63,687 (-19,563) on a3d38258d. streaming.obj's share 20,254 → 1,529, own 9 = 9,
  `.rdata` and copies (cen6) the same, RequestModel (4087e0) matching at all 64 count-window shifts, cwprobe
  `--full` 26/26 at 0. LINK drops the extra RequestIpl COMDAT for IplStore's copy (the original's 4044f0).
- **The pair it reversed:** RequestAnimations came out ahead of RequestTxd (ours 4071e0 against 407440). lst's
  #4365 moved RequestTxd's (RV) body back ahead of EmptyStreamingFunction1, so on cbb43827c RequestTxd is at 4070c0
  and RequestAnimations at 407200, in the original's order, and SetCdImage/RequestTxd is now the reversed pair:
  the own IL jumps from ClumpModelInfo.h straight into Vehicle.h, with no include gap between SetCdImage's `.pch` key
  (48,076) and RequestAnimations' (50,138). streaming 1,529 → 1,361. An in-class RequestTxd in Streaming.h costs
  AEPoliceScanner 4e6f60 its count room (-11..+0), so lst rejected it.

