# 2026-11-24: fin, `build.py --link7`, event.cpp's `.bss` is the `/Yc` unit's, and LIBCMT's 2 bytes (#3736)

**Job:** what's left before LINK 7.0 replaces GNU ld, but the function order and cpy5's items: event.cpp's `.bss`
(c8cdb8), LIBCMT's 2 bytes at 8370ce, fluff.cpp's 8 bytes at c6e980 (#4029), and what build.py needs to link with
`link7.py` instead of ld, with a `--link7` option off by default. Nothing about event.cpp's build settings is to land
without the maintainer.

**Done:**
- *`link7.script_reference`.* link7.py read ld's map for the object order, the library members linked and, for the
  names only config/aliases/ joins, the address the script sent each to and the names defined there. build.py's
  script (build/gta_sa.ld) has all of it before ld runs, so this reads it from there. Each input goes where `.` is:
  after a `__placed_` name, at the file's address for an object of asm/, aligned as its object says, as ld does. The
  names come from its objects and the script's assignments.
  - On the same build, it gives the same 928 objects in the same order as the map. It has every one of the map's
    195,805 names but ld's own, the `__placed_` ones, `__fltused`, `__except_list` and `___ImageBase`. Four
    defined twice (`??1CEntitySeekPosCalculatorStandard`, `_toupper`, `_exit`, `_tolower`) are at their first
    definition's address. LINK's link from it has the same command line and weak externals, and the same exe but
    for 5 bytes: the time stamps and the PDB's GUID, which postlink.py zeroes or replaces.
- *`build.py --link7`* (off by default) writes the script, then links with `link7.link()` from it instead of ld. It
  runs postlink.py's passes on LINK's exe and map for both exes and compares them as ever. Today it ends in `doesn't
  match`, as `link7.py --matching` does (the function order first). It writes no ld map, so try-func.py and the
  other tools that read one need a build without it.
- *The switch-over plan* is in ROADMAP.md (Phase 2) and #3736: the tools that read ld's map, the non-matching link,
  wine and Windows, CI's deps zip (it has everything link7.py links with), the IDE projects.

**Learned:**
- *event.cpp's `.bss` is that of the unit that makes the precompiled header.* `/Yc` compiles its own unit without the
  precompiled header, so event.cpp compiled `/Yc` gives the original's GA, MIN, 1_50, 100_3_6, GV, G_fGravity. That
  holds with no name, through a `#pragma hdrstop` at its top, and with the header's name.
  - No `/Yu` arrangement can give it: the matched initialisers (855e40-855ee0) put the definitions in the order MIN,
    1_50, 100_3_6, GA, G_fGravity, GV, and `/Yu` lays the six out in that order.
  - Measured on a scratch branch: event.cpp compiled `/Yc`, plus Android's `LastFiveKeyPresses[5]`, a row at c8cdb8
    and asm/'s file gone. build.py matches, and `--emulate-order --emulate-copies --compare` has no drift point but
    MD5Init's. That's every `.bss` byte at the original's address, fluff.cpp's included.
  - The header event.cpp makes is the build's: 6 units compiled `/Yu` of it have build.py's sections.
  - It isn't a separate project. event.obj sits in the game's run of objects, between WeaponInfo.obj and
    protCheck.obj, and LINK puts every command-line object ahead of every library member. osw.cpp and protCheck.cpp
    were built `/Yu`.
  - It fits the one file of a precompiled-header project that makes the header. Proposed for the maintainer in
    docs/decompiling.md#linking-with-link-70. The scratch branch is `fin-event-yc` (pushed, no pull request).
- *LIBCMT's 2 bytes.* strupr.obj's and mbtoupr.obj's `.text` are 1-aligned COMDATs. 8370ce is 2-aligned, so the 2
  bytes need mbtoupr.obj's `.text` 4- to 16-aligned, or an empty `.text` aligned that way loading between the two in
  one search of LIBCMT. No object of the game's can sit there, as command-line objects come first. `/ORDER` puts
  COMDATs first, and `/ALIGN`, `/MERGE` and `/SECTION` work on output sections. So it takes another build of a
  member. In link7.py, the only stand-in is an edited copy of LIBCMT.LIB, the maintainer's call.
- `__placed_x<address>` is named by its function's address, not its own. ld's map shows an object's names without
  their first underscore, but the script's names are the objects' own. A name set to another is resolved in that
  namespace (`_ZN19CDecisionMakerTypes7m_typesE` is asm/'s).

**Next:** the maintainer's choices (event.cpp as the `/Yc` unit; LIBCMT's 2 bytes); then the plan's steps 4 and 5
(the tools that read ld's map, the non-matching link).

**Gates:** see the pull request.
