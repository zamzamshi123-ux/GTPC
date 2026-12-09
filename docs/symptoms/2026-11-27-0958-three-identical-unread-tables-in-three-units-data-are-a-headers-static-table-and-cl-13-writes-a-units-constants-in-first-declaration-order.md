# Three identical unread tables in three units' data are a header's static table, and cl 13 writes a unit's constants in first-declaration order

Family: data

**Symptom:** the same table of string pointers sits three times in `.data`, each first in a different unit's data,
nothing reads any of them, and the strings exist once. The movie tool's 26 command names (#2746) were at 8cc318
(ahead of Camera.cpp's gPlayerPedVisible), 8ccff8 (after Fire.cpp's statics, before Globals.cpp's) and 8cd468
(after KeyGen.cpp's keyTable, before Main.cpp's statics), pointing into one run of strings at 862f98-8630dc in
Camera.cpp's `.rdata`. #4011 had made the strings 26 `extern const char` arrays in Camera.cpp, defined at its end in
reverse order with asm externs for the other two tables.

**Try:** a `static` table in a header that the three units include (mvt, #4232; main's MovieTool.h:13, included by
Camera.cpp:101, Game.cpp:125 and LoadMonitor.cpp:8), with the names as plain string literals:

```cpp
static const char *gapszMovieToolCommands[] = {
    "do-nothing",
    "New Actor",
    "Move Actor",
    ...
```

- **Why it fits.** Being `static`, each includer gets its own copy, first in its `.data`, as `/Yu`'s `.data` is in
  definition order and each include comes ahead of the unit's own globals. The literals are `??_C@` COMDATs: cl writes
  them in reverse table order, and LINK keeps Camera.obj's, the first in link order, so the one string run lands
  after Camera.cpp's own constants, last string first, as in the exe. The 6 and 5 zero bytes before copies 1 and 2 are
  cl's 8-byte alignment for an object of 64 bytes or more
  ([11-24-0125](2026-11-24-0125-cl-aligns-an-object-of-64-bytes-or-more-to-8-and-link-70s-debug-records-are-in-rdata.md));
  the previous rows take them (AEWeather's 110 → 116, Fire's B2 1 → 6).
- **Why the arrays didn't.** Declared ahead in a header, `extern const char` arrays come out at the front of
  Camera's `.rdata` (862f10, right after the header constants), and build.py fails by 690 bytes: cl 13 writes a
  unit's constants in first-declaration order, not definition order. aud101 (#4233) found the arrays were never
  backed: their reversed order is cl's own literal emission order, so the literal form needs no hand ordering.
- **What backs it.** aud101's exe scan (zsrv's scratch `fm/aud101/kit/refs.py`, absolute references) found exactly 78
  references into 862f98-8630dc, all from the three tables (3 × 26), and none to the tables. Android's source,
  libGTASA's strings and its DWARF have nothing of the movie tool (only ANDMovie's video playback), so the names are
  marked "real name unknown". clang drops an unread static and its DWARF, so libGTASA's silence doesn't say the
  original lacked one. The owners: Camera.cpp is forced by the `.rdata` run; Game.cpp over General.cpp is supported
  (General's `.rdata` has none of the shared header constants the others have, so it read few headers); LoadMonitor.cpp
  over Main.cpp isn't backed either way and is disclosed. (MovieTool.h:10-11 still says Main.cpp's two bytes of 1 after
  the third copy are in asm/; #4235 has since defined them in Main.cpp, main's Main.cpp:111.)

**The payment, and statics as evidence.** The include and table cost +28 symbols at every Camera.cpp count key.
#4232 paid 22 of them by removing 11 declarations (22 symbols) that PC has nothing of, under the 2026-11-23 rule: no
config row, no other reference in src, no map symbol, no functions.csv row (mblur.h's AddRenderFx, CheckWithinHudArea
and PosInside, TaskPlayer.h's GetStopTimer, PostEffects.h's three seam-remover functions and ResetRwRenderState, Boat.h's Next/PrevHandlingField,
train.h's GetNearestDoor). libGTASA's DWARF declares all 11 and Android's headers 9, so this rests on sum6's question 6
on #3296 (aud86's caveat on #4202), still open. aud101 found one fact against removing PostEffects.h's four: PC has the seam
remover's six statics (m_bSeamRemover, m_SeamRemoverMode, m_SeamRemoverShiftBottomRight at 8d5088, ...,
m_SeamRemoverShiftTopLeft at c402a8), all unread, so the seam remover isn't mobile-only and PC's original PostEffects.h
almost surely declared the four. A static nobody reads is evidence that a declaration was in PC's header. The
four aren't needed for bytes, only for room, and putting them back is the maintainer's call:

| | Camera | Init_overlay | train |
|-|-|-|-|
| before #4232 | -1..+11 | -4..+32 | -3..+32 |
| as merged | -7..+5 | -0..+32 | -1..+32 |
| PostEffects.h's 4 kept | -11..+1 | -4..+32 | |
| Boat.h's and train.h's 4 kept | -11..+1 | | -3..+32 |

(Init_overlay is -14..+32 on main since #4242.) Tool note: `data-rows.py --grow` stops with FileNotFoundError when
asm/bss is empty and untracked, as it is since #4224; a local `mkdir asm/bss` gets past it.
