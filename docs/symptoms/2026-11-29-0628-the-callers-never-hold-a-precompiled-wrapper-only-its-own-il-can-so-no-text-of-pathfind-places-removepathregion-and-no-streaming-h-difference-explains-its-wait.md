# The callers never hold a precompiled wrapper, only its own IL can, so no text of pathfind places RemovePathRegion and no Streaming.h difference explains its wait

Family: calls

**Symptom:** a one-line precompiled wrapper's copy is in pass 1 in ours and a round late in the original, and with it
the caller that inlines it. pathfind.obj's `CStreaming::RemovePathRegion` (src/Game/Renderer/Streaming.h:222,
`{ RemoveModel(index + RESOURCE_ID_DAT); }`) is at 44d080 in ours and 44e4c0 in the original, between Normalise and
ReInit, about 5.2 KB of LINK 7's image (pcb's anchor B,
[the image file](2026-11-29-0217-link-7-image-bytes-follow-the-copy-each-objects-shift-starts-from-not-the-count-of-copies-so-rank-by-anchor-and-charge-refused-functions-to-the-callee.md)).
TaskAnims' `~CTaskComplexPlayHandSignalAnim` (61bdf0) is the same case through `RemoveAnimations` (:224).

**Try:** don't look for it in the callers. pth3 (#3750
[7249561002](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7249561002); zsrv's scratch
`fm/pth3/t`, real cl 13 with `/Yc` + `/Yu`) put the wrapper shape in a `.pch`:

```cpp
struct S {
    static void ReqM(int i, int f);
    static void RemM(int i);
    static void ReqR(int i, int f) { ReqM(i + 25511, f); }
    static void RemR(int i) { RemM(i + 25511); }
};
```

- **No caller-side form holds RemR.** It stays at its `.pch` key in pass 1 with held callers (u2, `Sh() { ...
  S::RemR(i); Late(); }` with `Late` defined below), an own-header inline caller that is itself P-held (v2), callers
  in a cycle (v4), an address-taken use (v5), a static caller (v6), UpdateStreaming's shape (v8) and other argument
  types (x1). Enum, in-class `static const` and namespace-`const` offsets don't hold it (w1-w3), nor does a RemM
  declared after RemR (w5).
- **Only RemR's own IL can:** a later own body of the callee, `void S::RemM(int i) { nodes[i] = 0; }` after `Sh`
  (u3: `ReqR Ld RemM RemR Sh`), or a later inline helper in its body, `RemM(Dat(i))` (w4), which also writes
  `Dat`'s copy.
- **In pathfind itself** (scratch `fm/pth3/s`): moving Shutdown after UpdateStreaming (s1), the removal branch first
  (s2) or dropping Shutdown's #4216 block (s3) leaves RemovePathRegion where it is. A probe that can't link, s3 plus a
  `CStreaming::RemoveModel` body at the unit's end (s4), makes it wait: out 4 → 3, own 0, RemovePathRegion after
  Normalise and ahead of ReInit (44e4c0), and Shutdown at the original's 450950 **without** its dead block.

So **#4216's Shutdown tag stands in for this wait** (src/Game/Control/pathfind.cpp:2300): the original's Shutdown is
held because it inlines a waiting RemovePathRegion (S), not by anything in its body. Finding the wrapper's cause
would retire that tag too. CheckGrid's #4216 block (:634) is unaffected.

**Nothing in Streaming.h or the `.pch` explains it either.** stw (#3751
[7251592795](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7251592795); zsrv's scratch
`fm/stw/r8`) checked the causes a header could give:

- **H1, a later helper in the wrapper / H2, an inline `RESOURCE_ID` base:** libGTASA (theirs) has every wrapper in the
  class at their Streaming.h:372-394, and its 72 inline records of the 10 wrappers have none nested, pathfind's
  :5984/:6205 and TaskAnims' :784 included. `RESOURCE_ID_*` has no DWARF name, so it's a macro, as Android's
  `#define`s. The exe has no helper copy: the only tail-jumps to RemoveModel (4089a0) are the six wrapper copies
  (404510, 40c180, 40c1a0, 40c1c0, 410360, 44e4c0) and RenderWare's 731a57, and any later helper leaves a copy
  (black box b1, even `__forceinline`). A shared base inline doesn't hold (b2).
- **H3, constant forms / H4, a declaration or definition order:** no hold (pth3's w1-w3, w5; stw's b3, an
  out-of-class inline after the class).
- **H5, a `.pch` order:** impossible by the keys. RequestPathRegion is at 49,907 and RemovePathRegion at 50,028,
  against pathfind's own Init at 128,651, so no order splits RequestPathRegion (in the original's head run) from
  RemovePathRegion (late). The columns are one template shifted by name length, so mobile shows no textual
  difference between the wrappers that wait and those that don't.
- **A header-wide wait (P1b, a probe):** RemovePathRegion and RemoveAnimations calling a later in-class
  `RemoveScript(index + X - SCM)`, 0 new symbols. All 338 main-`.pch` objects keep their bytes and `.bss`;
  TaskAnims 2 → 0 out, pathfind 4 → 3. But AnimManager's Shutdown (4d4130) goes a round late, where the original
  inlines RemoveAnimations at 4d4133 and isn't late, and streaming gets 2 more out: image +2,187. So
  **RemoveAnimations' wait is unit-side**, not a header property, and RemovePathRegion's has no backed text.

The wrapper census agrees: of the 23 CStreaming wrapper copies, only pathfind's RemovePathRegion is out of its head
run, apart from streaming.cpp's own Remove* (F-held on RemoveModel's later definition). IplStore's RemoveIpl (404510)
and ColStore's RemoveCollisionModels (410360) are in place. Both originals fit a wait on a later own-text body of
the unit, pth3's s4 or own4's option A
([journal](../journal/2026-11-29-0500-own4-the-last-four-own-functions-out-of-place-no-backed-form-three-invented-ones-measured-and-one-cause-for-taskanims-and-pathfind.md)),
which is a unit-side cause no text shows.

**Measured invented options, for the maintainer** (stw, on main 87449dc22, image 47,874): **s3**, RemovePathRegion
waiting in pathfind only, with #4216's Shutdown block removed: image **-5,157**. **s2**, s3 plus TaskAnims' wait from
P1b: **-8,813**. #4356's dead reference
([cl 13 holds the first cycle partner](2026-11-29-0217-cl-13-holds-the-first-precompiled-call-cycle-partner-a-function-references-so-a-held-partners-copy-says-which-reference-came-first-and-requestanimations-needs-an-invented-one.md))
is still needed under both.
