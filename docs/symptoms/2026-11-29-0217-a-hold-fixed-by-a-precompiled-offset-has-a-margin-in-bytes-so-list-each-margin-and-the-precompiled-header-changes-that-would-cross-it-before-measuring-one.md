# A hold fixed by a precompiled offset has a margin in bytes, so list each margin and the precompiled-header changes that would cross it before measuring one

Family: calls

**Symptom:** an own function that a backed order put in place is out again after a change that doesn't touch its unit:
a header moved in src/Game/precompiled.h, or bodies added to one. The unit's text is the same, but its function now
waits (or no longer waits) on a `.pch` body.

**Try:** the hold is a comparison of two offsets: the `.pch` body's offset, which depends on everything ahead of it in
the precompiled header, and the own function's key, which depends only on the unit's own text. So each such fix has a
margin, and a `.pch` change that moves enough bytes across it undoes the fix. aud135 (#3750
[7244619573](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7244619573), note to wp1 on #3751
[7244644515](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7244644515)) measured the two from
own19's #4338 on the /O2 `.pch` 050705fc0f440dfa:

| own function | waits on | offsets | margin | crossed by |
|-|-|-|-|-|
| loadingscreen's RenderSplash (src/Game/FrontEnd/loadingscreen.cpp:101), not held | `CRect(float, float, float, float)` at 0xa7e4 | RenderSplash's key 0xa88a, after NewChunkLoaded's 578 bytes of IL (:64-68) | **166 bytes** | more than 166 bytes of bodies added ahead of 0xa7e4 (anything in Timer.h..tag.h, precompiled.h:38-54), Streaming.h moved back (+3,819), or loadingscreen's own IL ahead of RenderSplash shrinking by 166 (Camera.h, AudioEngine.h, General.h and font.h are own IL there) |
| AnimManager's GetAnimation(uint32) (src/Game/Animation/AnimManager.cpp:137), not held | GetHashKey at 0x786e | its key 0x7fec | **1,918 bytes** | more than 1,918 bytes of bodies added ahead of GetHashKey (AnimManager.h is precompiled.h:46) |

For WP1's two list moves that gives a prediction without a build: sprite2d.h or Rect.h moved **after** AnimManager.h
only takes `CRect` earlier (Rect.h comes in through entryexits.h, :55), so neither bound is touched. Moved **ahead** of
AnimManager.h, Rect.h's run (about 0xa763-0xb38a, ~3.1 KB) pushes GetHashKey later by more than 1,918, so
GetAnimation(uint32) is held again.

**What the later measurements show.** The doc72 file on
[a `.pch` change reopening holds](2026-11-28-1901-a-precompiled-header-change-reopens-the-holds-it-moves-so-re-read-the-units-whose-gaps-it-crossed-and-their-backed-orders.md)
has how #4332 made these margins. Since:

- **#4346** (the empty `.pch` for 16 units) lists neither loadingscreen nor AnimManager and leaves precompiled.h as it
  was, so both margins are untouched (wp1, cpo5).
- **wp6's lever 2** (handy.h's bodies at 10 places in the list) reports loadingscreen's two own functions held again and
  AnimManager losing 1 or 2 own functions
  ([wp6's journal](../journal/2026-11-29-0140-wp6-the-quaternion-pair-in-compressedfloat-h-and-the-precompiled-headers-levers-measured-for-a-ruling.md)).
  handy.h adds bodies, which is the direction the table warns about. The journal gives totals per place, so which places
  cross which margin isn't in it.
- **pchz's `cw_end`** (CutsceneMgr.h and weather.h moved to the end, #3751
  [7249101494](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7249101494)) takes bodies *out* from
  ahead of `CRect`, which widens RenderSplash's margin, and both headers come after AnimManager.h. Own stayed at 9, as the
  table predicts.

So before a precompiled.h change, find which of these offsets it moves and by how much, and re-measure only the units
whose margin it crosses. The list is short now, but every backed order that depends on a `.pch` offset adds a row.
