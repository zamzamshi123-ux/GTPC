# A compiler-generated member is written after the declaration holding its first user, `??_H` is one helper per unit, and a call to a held inline holds its caller even uninlined

Family: classes

**Symptom:** a constructor with a member array, a function that copies a struct, or a `delete[]` waits in one unit and
not in another, and the generated copies (`??_H`, implicit `operator=`, copy constructor, constructor and destructor,
`??_E`) come out at places the earlier rules don't give. R10
([11-27-2129](2026-11-27-2129-cl-13-writes-an-implicit-destructors-copy-at-the-first-global-of-its-type-and-a-constructor-needing-a-generated-helper-waits-to-the-end-of-pass-1.md))
said a constructor needing a generated helper always waits.

**Try:** imp2's rules G1-G7 (#3750
[7251381778](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7251381778); zsrv's scratch
`fm/imp2/t`, 30 real cl 13 black boxes, 9 with a real `/Yc` + `/Yu` `.pch`, their IL read from a cl copy that keeps
its intermediate files). They refine
[the first-user rule](2026-11-26-1001-cl-13s-holds-forward-calls-hold-callers-an-implicit-member-holds-its-first-user-once-per-constructor-link-and-pass-mates-come-out-in-definition-order.md).

- **G1.** A generated member's IL record is made where its first referring body is parsed, right after the top-level
  declaration that holds that body: after a function, or after the whole class with all its in-class bodies (c1).
  Any parsed body counts, even an inline nothing calls (p1, p3).
- **G2.** If that first user is precompiled, the record is in the `.pch` at that offset and no unit makes its own
  (p4). Own bodies keyed below it wait and ones above it don't. Our three `.pch` files hold no `??_H` record, so
  every unit's `??_H` is its own.
- **G3.** Otherwise the record comes right after the first own user, and that user waits one round per generated link.
  b1, where `PI`'s implicit `operator=` needs `PD`'s, which needs `R`'s user-declared one:

  ```cpp
  struct R { int a; R& operator=(const R& o); };
  R& R::operator=(const R& o) { a = o.a + 1; return *this; }
  struct PD { R r; int b; }; struct PI { PD pd; int c; }; PI gA, gB;
  int f0() { return g + 0; }
  void U() { gA = gB; }
  int f2() { return g + 2; }
  void L() { gB = gA; }
  int f4() { return g + 4; }
  ```

  gives `R= f0 PD= f2 f4 PI= L U`: `PD=` in pass 1 at U's slot, `PI=` in round 2, U in round 3. A later user is in
  place only while the member is in pass 1 (b2: `R= f0 PD= f2 L f4 U`). Once the member waits, later users come out
  right after it, in its round (b1's L, b7's `PI= L L2 U`). This refines #4359's "each later user comes out in place":
  that's replay's RestorePlayerInfoVariables after `CPlayerInfo::operator=` (45def0), in the copy's round.
- **G4.** `??_H` is one helper for every element type in the unit, so only the unit's first `??_H` user waits. a8:

  ```cpp
  struct V { float x, y, z; V() {} };
  struct W { int k; W() {} };
  int f0() { return g + 0; }
  int e1() { W arr[8]; return arr[g].k; }
  int f2() { return g + 2; }
  int e3() { V arr[6]; return (int)arr[g].y; }
  int f4() { return g + 4; }
  ```

  gives `V() W() f0 _H f2 e3 f4 e1`: e1 waits, e3 doesn't. So R10's "always" holds only for the first user: an
  earlier local array (a4), another class's in-class constructor (a6) or a precompiled body (p4, p5) takes the wait
  instead.
- **G5.** An inline and an out-of-line constructor with a member array follow the same rule; only the record's place
  differs (after the class, a1; after the definition, a2). Their callers wait whether they inline the constructor or
  call it (e1, e2).
- **G6.** The `.pch` (P) rule counts any reference to a precompiled body, an address too: the constructor pointer
  `??_H` takes holds the user (q1, q3), and so does a plain `&inline` (q4).
- **G7.** Under `/GX`, an element type with a destructor gets LIBCMT's `??_L`/`??_M`, which are external and hold
  nothing (d1). `??_E` is generated like `??_G`: the first `delete[]` user waits, and `??_E` comes right after it.
- **A correction to hld5.** A call to a held inline body holds its caller whether or not cl inlines the call, except in
  a call cycle (e1-e4). e4 calls a large held inline `w()`, which calls a later-defined `later()`, from
  `int u2() { return w() + g; }`, and u2 waits though `w()` isn't inlined. hld5's sim.py exempted a held inline with an
  out-of-line copy, its proxy for "called, not inlined"
  ([hld5's file](2026-11-28-1157-hld5s-whole-program-hold-predictor-p-f-s-puts-our-order-right-but-for-1697-of-24810-functions-and-a-call-to-a-waiting-out-of-line-function-waits-too.md)).
  Every called inline has a copy, so the exemption only fitted cheat's BeachPartyCheat ↔ ClearVehiclePopulationCheats,
  which is a call cycle.

**The predictor.** imp2's scratch `fm/imp2/kit/sim2.py` is hld5's sim.py with G3, "a held body holds its referrers
unless they're in a call cycle", per-unit `.pch` (main, empty, maths, none) and the generated copies named and scored.
On all 368 cl 13 units (IL from main 87449dc22):

| | functions | predicted vs ours | predicted vs the original | units exact |
|-|-|-|-|-|
| hld5 | 25,318 | 1,663 | 1,118 | 248 |
| sim2 | 25,781 | **1,336** | **810** | **286** |

81 units get better and none worse: PedAttractor 56 → 23, carctrl 38 → 7, streaming 24 → 3, Camera 17 → 0,
AEUserRadioTrackManager 16 → 3, Collision 9 → 0, Init_overlay 8 → 0 (against ours). 3 of the 463 generated copies
scored are mispredicted. It leaves virtual implicit destructors, `??_G` and `??_E` to
[vtx's rule](2026-11-29-0628-the-first-function-that-stores-a-vtable-anchors-its-group-of-inline-virtuals-in-definition-order-and-each-member-waits-by-its-own-key.md),
and the two compose: pred3's merged sim3 (all 368 units, on cbb43827c) reproduces sim2's 1,335 / 808 / 287 and
gets 302 / 281 / 318 with `--vt`.

**cover's `CPointList()` (2,013 image bytes) was read as blocked** (wrongly: see the correction below). It's cover's first `??_H` user (G4) and a P gap
(`CVector()` at `.pch` 13310 against key 4425). Under every `.pch` (main, maths, empty, none) it stays 1 out.
formation.obj holds the same constructor in ours and in the original, so formation.h is right and cover's parse
differs. A scratch move of `#include "TaskAllocator/formation.h"` (src/Game/Task/cover.cpp:2) after ModelInfo.h frees
it (Camera.h's `CCam()` becomes the first `??_H` user), but every such move changes cover.obj's `.bss` from 0xb20 to
0xb1c. Android's cover.cpp and cover.h include what ours do, so nothing backs a move.

**Correction: cover's move is same-bytes, and it landed** (gen2, #4371, merged 16:42Z; #3750
[7259119294](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7259119294); zsrv's scratch
`fm/gen2/s/cover`, `sweep.txt`). The `.bss` change was a measurement slip, not a rule: imp2's scratch `base.obj`
(`fm/imp2/s/cover/base.obj`) had been overwritten by its PCHMODE=none run, which has `.bss` 0xb20 in bucket order, and
the moved variants were `/Yu` compiles (0xb1c). Under the real `/Yu` `.pch` the build's cover.obj, the base and all 20
places of formation.h give one order-independent fingerprint (`fm/gen2/kit/norm.py`: every COMDAT's disassembly with
its relocations by name, and the `.bss`/`.data` symbol offsets). `.bss` is 0xb1c, with m_aPoints at 0x28 and
m_ListOfProcessedBuildings at 0xb18, the original's c197c8 and c1a2b8.

- **Where the flip is:** places after ColModel.h to matrix.h still leave 1 out; every place from after ModelInfo.h on
  gives 0 with the same bytes. There Camera.h's in-class `CCam()` (CVector arrays), reached through ModelInfo.h →
  BaseModelInfo.h, is parsed first and becomes the unit's first `??_H` user (G4). It isn't called, so it has no copy,
  and `CPointList()` stops waiting. #4371 takes the nearest working place (src/Game/Task/cover.cpp:12-16, a layout
  comment and no tag, 12:43Z). libGTASA's line table also lists formation.h after ModelInfo.h/World.h, which is weak:
  clang's file table follows first use, not parse order.
- **Gates** (main 40e36f73d → head): `matches` twice, try-func `--all` 0 failed, `--nonmatching`, check-relocation
  0/0, data-coverage 0x0; LINK 7 `.text` in place 0x422ec2 → 0x423684, objects at address 820 → 821, own 4 = 4; seq3
  165 → 164, copies 188 → 187, pairreg 1 fixed, 0 regressed; image 41,919 → 39,899 (patched 40,373 → 38,353); strict
  0 SUSPECT; cwprobe `--full` all at 0 with the 26 maps identical; objcmp only COMDAT order; bssdump 0 of 1,036.
- **G1r, G1 for include moves:** a generated member's record is made after its first referring **parsed** body, so an
  include move that puts another user (even an uncalled in-class body like `CCam()`) ahead of the old first user moves
  the record there, and the old user stops waiting. `fm/gen2/kit/incl2.py` wraps pred4's `incl.relayout`: after the
  relayout, each own generated node whose lowest-keyed referrer changed is re-keyed to that referrer's key + 0.5, where
  pred4 had it ride with the piece before it (`search5.py`, `show5.py`; G1R=0 is pred4 as it was). Over every single
  include move on 40e36f73d: cover has no candidate under G1R=0 and its landed move comes out best under G1R=1;
  units with candidates 14 → 15, candidates 208 → 235 (all 27 new ones cover's), best gains 24 → 25, no other unit's
  best candidate changed.
- **The same search finds watercannon's move** (a P gap, not a generated member), which wcn landed as #4376
  ([the copies-only file](2026-11-28-1901-an-include-line-is-copies-only-when-the-originals-run-has-that-headers-own-copies-there-and-il-only-when-it-is-there-for-byte-room.md)).
  gen2 also traced AEWMADecoder's `??_G`/`??_E` (669 bytes) to a misattributed row: nullsub_284 (502ee0, `ret 8`) is
  CAEWaterCannonAudioEntity::AddAudioEvent (theirs, libGTASA's AEWaterCannonAudioEntity.cpp:69, a 2-byte empty body;
  declared at src/Game/Audio/AEWaterCannonAudioEntity.h:41 and defined nowhere), the first function of
  AEWaterCannonAudioEntity.obj, where main had it as AEWMADecoder.cpp's `Func502ee0`. Moving that row (functions.csv, labels, matched) lets Initialise sit after FillBuffer
  and gives 1 → 0 in a scratch compile. It's a config change, which the maintainer's cpo7 landed as #4381 (merged
  18:27Z): AddAudioEvent defined at its DWARF place in AEWaterCannonAudioEntity.cpp, the row moved, Initialise after
  FillBuffer; copies 179 → 178, image 31,597 → 30,928, same bytes
  ([cpo7's entry](../journal/2026-11-29-1759-cpo7-census-the-bytes-outside-text-are-shifted-runs-pads-the-compact-gap-is-five-refusals-and-502ee0-is-addaudioevent.md)).
