# EventHandler's and AEWeather's `.rdata` knot came undone in two steps, and the right first step dropped main to 75%

Family: data

**Symptom:** LINK 7's `.rdata` in place falls from 90.25% to 75.50% (0x40ee4 → 0x36521 of 0x47f22) on a PR that puts
one object's literals in the original's order, as #4288 did for AEWeatherAudioEntity.obj. Here the fall was the
knot that doc65's
[11-27-1648](2026-11-27-1648-a-stubs-identity-and-use-can-come-from-both-binaries-literals-and-eventhandlers-4b8760-is-getmaxbloodpoolradius-held-by-a-three-part-rdata-knot.md)
describes, half undone. Two errors cancelled
([11-27-0958](2026-11-27-0958-two-wrong-offsets-that-cancel-pass-bytes-in-place-so-measure-link-7-per-commit-and-expect-a-right-fix-to-look-like-a-regression.md)):

- EventHandler.obj's `__real@3f400001` was late, which gave a +8 band;
- AEWeather's literal order took most of it back.

Fixing AEWeather first exposed EventHandler's +8 over the rest of the section.

**Try:** when a right fix drops a section, look for the other half of a cancelling pair and land it next. The
section comes back in one step. What happened, in order:

1. **rdl's warning** (#3736 7214809565, in 11-27-0958). rdl relinked with only named objects' `.rdata` reordered.
   EventHandler.obj in the original's order alone gave 24.44%, and EventHandler's and AEWeather's together gave
   99.32%, so rdl's advice was to land the two together. They landed apart, as it turned out, with `main` low in
   between.
2. **ehs's identification** (#3750 7221466246, doc65's 1648 file). The 4b8760 stub (`fld [__real@3f400001]; ret`) is
   `CTaskSimpleDead::GetMaxBloodPoolRadius`. The trial patch matched, but on its own it took `.rdata` from 90.23% to
   24.39%, so it was held back.
3. **The maintainer's aeh** (#4286, journal
   [2330](../journal/2026-11-27-2330-aeh-the-audio-headers-out-of-the-precompiled-header-paid-by-pool-hs-dwarf-layout.md);
   landed as #4288, cab4ae61a). With the audio headers out of the precompiled header, AEWeather's literals came out in
   the original's order: 1.75f, 1.0526f, the pad, 0.25, 0.0375f, 0.3563f, as at 862e2c. Each object's own `.rdata`
   layout improved: symbols at their object's offset went from 8,775 to 8,787 of 8,955. But the absolute addresses got
   worse, and `main`'s `.rdata` in place fell to **75.50%** (0x36521). The maintainer named the one cause left
   (#3751 [7228618053](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7228618053)). EventHandler.cpp's
   `__real@3f400001` is at 85b9cc in ours, against 85b900 in the original, inside the vtable group at 85b898. A double
   then needs an alignment pad, and everything from 85ba80 to 875380 sits +8.
4. **ehs2's #4294** (adc777a40) landed the identification on that `main`, and `.rdata` came back:

   | LINK 7 on `main` | before (513490fac) | after (adc777a40) |
   |-|-|-|
   | `.rdata` in place | 0x36521 of 0x47f22 (75.50%) | **0x47ac6 (99.62%)** |
   | `.rdata` objects at the original's address | 128 | **335** |
   | `.text` in place | 0x3f7d4e | 0x3f7d48 (-6, an artifact: [the next file](2026-11-28-0151-link7s-text-in-place-can-count-a-mov-eax-imm-ret-with-another-immediate-as-equal-as-both-immediates-read-as-branches-into-the-image.md)) |
   | own functions out of place | 18 | 18 |
   | seq3 | 423 | 424 (the stub is a copy now, out of order with the rest of its run) |

   Those are aud120's numbers (#3750 [7231774111](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7231774111)).
   doc67 measured `main` 7e5aa8499 fresh and got the same `.rdata`: 0x47ac6, 335 of 342 objects at the original's
   address, and `.rdata` input groups 325 of 332.

**The code that landed** (TaskBasic.h:327, EventHandler.cpp:2628):

```cpp
// TaskBasic.h, in CTaskSimpleDead (libGTASA's TaskBasic.h:814)
static float GetMaxBloodPoolRadius() { return 5000 * 0.00015f; }
// EventHandler.cpp, CEventHandler::ComputeDeadPedResponse
if (fRangeSqr < CTaskSimpleDead::GetMaxBloodPoolRadius() * CTaskSimpleDead::GetMaxBloodPoolRadius() &&
```

The evidence for the name and the use (aud120 re-checked it all):

- `5000 * 0.00015f` is 0x3f400001. Squared in float, that is exactly 0x3f100002; 0.75f² would be 0x3f100000.
- In PC's exe, 0x3f400001 is in `.rdata` once, at 85b900. Only the stub (4b8762) and CTaskSimpleDead::ProcessPed
  (63097a) load it.
- 0x3f100002 is at 85b9f4, and only ComputeDeadPedResponse's `fcomp` at 4b94e4 loads it.
- libGTASA's pool words for that compare (armv7 37fa20, arm64 7456d8) are 0x3f100002 too.
- libGTASA's DWARF has the function at TaskBasic.h:814 as a declaration only. That fits an inlined call: r15c folds
  `r() * r()` to a constant and leaves no inlined-subroutine record (aud120 checked its variants' `.o` files).

config/matched's 4b8760 row was renamed by `try-func.py --accept`, not by hand. The product of two calls is plain and
adds no local. A `fRangeSqr` local would cost EventHandler one count.

**The payment, and what it turned out to be.** The radius body alone cost train.cpp's 6f8170 +1, its only hole on
cab4ae61a. ehs2 paid with `const CTask *GetTask(const int i) { return m_tasks[i]; }` in CTaskComplexSequence
(TaskBasic.h:795), and nothing on PC calls it. aud120 found the body is the original's text, not a stand-in. Both
arches' DWARF have an abstract inline instance of `_ZN20CTaskComplexSequence7GetTaskEi` (DW_INL_inlined, with only a
specification, so in-class at libGTASA's TaskBasic.h:2185, parameter `i`). They also have one inlined call, in
mobile-only `CTaskSequences::Save` (libGTASA's TaskBasic.cpp:3769, row 2185:47 on the `m_tasks[i]` load). PC has no
copy only because nothing calls it. #4294's comment "no libGTASA unit has code for it" was wrong, and aud120's #4297
(comment only, merged as c2529e6f6) corrected it. Two things followed:

- **A bare declaration is worse**, not cleaner. It contradicts the DWARF's body, and on adc777a40 it fails train
  6f8170 by 4 bytes (+3, train's hole).
- **The payment isn't needed any more for the bytes.** Since #4290, the radius alone matches on 5dbcad871 and
  adc777a40. With the body, the rooms are EventHandler -5..+32, PedGroup -1..+4, train -1..+32. Without it, they're
  -1..+32, -1..+4, -31..+1. aud120 recommends keeping it for train's upward room. Whether #3833's rule ("a member
  libGTASA *defines* that PC lacks is mobile's addition") covers an uncalled in-class inline is the maintainer's call.

**What's left of the knot: 4 bytes in EventHandler.obj.** CEventLeaderExitedCarAsDriver's vtable (0x44 bytes) is at
85b898 in the original, ahead of the stub's literal. Ours comes after the task constructors' vtable group (+0xf0),
because its constructor's copy comes with Events.h's copies, and EventHandler.cpp includes Events.h last (since #4261,
for #4242's `.rdata`). Definition and member order can't move it
([11-27-1648's vtable-group file](2026-11-27-1648-a-vtable-group-with-an-inline-constructor-is-anchored-where-its-class-is-declared-so-no-cpp-construction-order-moves-it-only-include-order.md)).
The lever is include order: Events.h earlier in EventHandler.cpp, retried now that AEWeather is right. That should
also undo seq3's +1. The rest of `.rdata`'s 0x45c bytes off start at 858b10, which link7 attributes to
AEWeaponAudioEntity.obj (dat's
[journal](../journal/2026-11-27-2043-dat-link-7s-data-side-every-object-left-follows-code-order-but-radars-pch-knot.md)
has streaming.obj's swapped pair there). Radar.obj's 16-byte precompiled block is the one data cause dat found that
isn't code order.
