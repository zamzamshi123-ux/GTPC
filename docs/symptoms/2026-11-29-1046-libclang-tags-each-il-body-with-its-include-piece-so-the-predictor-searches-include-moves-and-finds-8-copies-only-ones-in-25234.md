# libclang tags each IL body with its include piece, so the predictor searches include moves and finds 8 copies-only ones in 25,234

Family: tools

**Symptom:** you want to know which single `.cpp` include line would put a unit's copies in the original's order,
and whether that line is copies-only (untagged, 12:43Z) or there for IL room (FAKEMATCH, 14:21Z;
[the grading file](2026-11-28-1901-an-include-line-is-copies-only-when-the-originals-run-has-that-headers-own-copies-there-and-il-only-when-it-is-there-for-byte-room.md)).
[pred3's predictor](2026-11-29-1046-the-merged-order-predictor-gets-318-units-exact-and-its-search-of-every-backed-definition-order-finds-one-gain-which-a-count-window-blocks.md)
can't try one: il-dump's records say nothing about which file a body came from.

**Try:** pred4's include-move predictor (#3750
[7252509386](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7252509386), the fleet note on #3751
[7252509592](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7252509592); zsrv's scratch
`fm/pred4/kit`, README.txt there). It sits on pred3's `lib3.py`:

- **`attr.py SRC MODE OUT.json`** parses the unit with libclang (the `clang` Python bindings of zsrv's scratch
  `fm/acc/py`, the system's libclang 23, target `i686-pc-windows-msvc`, so names come out MS-mangled, with aud83's flags
  and headers and `-include` of the unit's `.pch` header). It gives every function body's definition file and line by
  its decorated name, and clang's include tree, in about a second a unit. All 371 units are cached in `fm/pred4/ast`.
- **`incl.py`** tags each own IL body with its file and its *piece*: the text between two of that file's include
  lines. The unit's text is a depth-first walk of the `.cpp`'s include lines, entering a header once, with the
  `.pch`'s headers already seen (their text never moves). Bodies clang has no definition for (implicit members,
  template instances, unnamed ones: about 3/4 of the IL bodies, a third of the emitted copies) ride with the piece
  before them in key order. `relayout()` walks a changed include list and lays the pieces' IL spans out in the new
  order, as key overrides for `lib3.predict`. The identity relayout changes 0 keys.
- **`val.py PR...`** takes today's IL with the `.cpp`'s include order put back to a landed PR's parent and prints the
  gain it predicts per unit.
- **`search4.py [--unit ST ...] [--json OUT] [-j N]`** tries every single move of a `.cpp` include line, and every
  insertion of a line for a header the unit reaches indirectly, ahead of where it comes in now. **`filt.py s4.json`**
  is the copies-only test, and **`show4.py ST HEADER BEFORE [-v]`** shows one candidate against the original's
  addresses.

**Accuracy on the landed include PRs** (val.py): the sign is right in every unit, and the gain is exact in 14 of the
17 units where the PR gives a per-unit number. #4325 3/3; #4354 6/7 (carai over by 2); #4315 2/4 (PedIntelligence
and script over by 1); #4365's script11 exact; #4333 and #4347 consistent; #4366 the right direction. Of the
search's own picks, a real scratch compile (`kit/uc.py`, the unit's flags and `.pch`) confirmed 4 of 5.

**What the search found.** On 226381cff, all 371 units with `-j 8` in about 8 minutes: 78 units have copies predicted
out of place, **25,234** distinct candidate orders, 210 predicted better with own not rising. The copies-only test
asks two things of each: (a) every copy the move puts in place has its text in a header whose first inclusion the move
changes; (b) in the new parse order, the moved headers' copies sit between their new neighbours' copies at the
original's addresses. 196 fail (a): the fix comes from a `.pch`, held or unattributed copy, an IL-gap effect.
6 fail (b) (IplStore's Heli.h and Weapon.h, streaming's General.h twice, TaskCar's Automobile.h and train.h). **8
pass**, which are five fixes:

| unit | line | predicted | scratch compile | now |
|-|-|-|-|-|
| Physical | matrix.h first, ahead of ColModel.h (or Placeable.h inserted there) | 1 → 0 | 1 → 0 | landed, #4368 |
| carai | TaskPolice.h ahead of VehicleModelInfo.h | 4 → 3 | 4 → 3 | landed, #4369 |
| carctrl | ColModel.h ahead of Pools.h (or carctrl.h) | 7 → 6 | 6 → 5 | landed, #4369 |
| taskallocator | PedGroup.h first (ahead of TaskBasic.h or stdio.h) | 4 → 3 | 2 → 1 | dropped: image +13 |
| carctrl | Debug.h ahead of player.h | 7 → 6 | 6 → 6 | not confirmed, a predictor miss |

The last two are in [the copies-only fit file](2026-11-29-1046-a-copies-only-include-line-can-fit-short-of-exact-or-cost-image-bytes-through-the-rdata-section-order.md).
src/Game/Core/Physical.cpp:1 is the landed Physical line: CMatrix::Rotate (541e90) ahead of ColModel.h's
CCollisionData::GetNoOfLines (541eb0) in the original.

**The free include space is nearly used up.** The 26 units nobody has claimed hold 51 copies out of place (AnimManager
10, entryexits 7, replay 4, pathfind 4), and no single include line in any of them is copies-only: their rows are
`.pch` or cross-header ones, or held. A `.cpp` include move renumbers only its own unit, so in a unit with a
count-fragile function (PedGroup, Camera, ControllerConfig, Stats, Init_overlay, EventHandler, shopping, train,
carctrl, carai, AEPedSpeech, AEPoliceScanner, StencilShadows, streaming) run try-func on top: the predictor doesn't
model symbol numbers.

**"Used up" holds only for single lines.** carctrl's last 5 copies needed eight lines moved together (mrg, #4372), as a
header first reached through a parent takes the parent's place; cover's needed G1r (a generated member's record
follows its first parsed user), which pred4's `incl.py` didn't model. Both are in
[the multi-line file](2026-11-29-1813-a-header-first-reached-through-a-parent-takes-the-parents-place-so-some-copy-runs-need-several-include-lines-moved-together-and-a-single-line-search-cant-see-them.md)
and [the generated-member file](2026-11-29-0628-a-compiler-generated-member-is-written-after-the-declaration-holding-its-first-user-h-is-one-helper-per-unit-and-a-call-to-a-held-inline-holds-its-caller-even-uninlined.md).
pred4's `attr.py` names libclang 23.1.4; the system's is now 23.1.6, so use res's copy (zsrv's scratch
`fm/res/kit/attr.py`).
