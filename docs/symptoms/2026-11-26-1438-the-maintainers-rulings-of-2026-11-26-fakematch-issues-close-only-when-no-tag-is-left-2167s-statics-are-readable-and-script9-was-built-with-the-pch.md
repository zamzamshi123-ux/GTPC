# The maintainer's rulings of 2026-11-26: FAKEMATCH issues close only when no tag is left, #2167's statics are readable, and script9 was built with the PCH

Family: tools

**Symptom:** a FAKEMATCH issue's remaining tags are proved blocked, and it's unclear whether to close it. Or a form
like #2167's, or #4010's precompiled-header question, comes up again. Round 4's summary (sum4, #3296) asked the
maintainer six questions. These are the answers given on 2026-11-26.

**Try:** follow the rulings.

- **Issues close only when no tag is left** (Q6). The maintainer reopened #2781 at 09:16Z. It had been closed with three
  tags still in replay.cpp (main's replay.cpp:2119, 2349 and 2369). A proved-blocked issue stays open as debt. Close a
  FAKEMATCH issue with `Closes #N` only when its last tag is gone, as #4192 did for #2735.
- **#2167's cache-clearing statics are readable** (Q3, #4188, 10:26Z, which closed #2167). The four statics in
  d3d9rendst.c, whose split and `return TRUE;`s fit VC6's inline budget, are accepted untagged with a note (main's
  d3d9rendst.c:448). It doesn't carry over to a helper that fits only by bypassing the budget (`__forceinline`, #2462) or
  to cl 13 code, where the original would have a copy (#2892): see
  [the static-copy rule](2026-11-26-1438-vc6-leaves-no-copy-of-a-static-it-expands-at-every-call-and-cl-13-always-leaves-one.md).
- **D3D9CUBEFORMATSET is readable** (Q2, answered on #3296 at 10:18Z). #4167's SDK-style `MACRO_START`/`MACRO_STOP`
  statement macro in d3d9dxttex.c stays untagged, and so do skind3d9generic.c's D3D9SKIN* blend macros. #3039 stays
  open for its DXT1 scan's copied test (main's d3d9dxttex.c:1379).
- **script9.cpp was built with the precompiled header** (Q5, 10:29Z). As a `NO_PCH_UNITS` entry its bytes match and the
  COLMISSION `.rdata` order comes out right with a plain read, but 2 of its 6 header constants in `.bss` come out of
  the original's order (GAME_ACCELERATION_CONST first, G_fGravity and GAME_VELOCITY_CONST swapped), so their
  initialisers at 84b020-84b0c0 differ by 7 bytes. Three functions come out early as well (IsEntityWithinSearchLight,
  IsEntityWithinAnySearchLight and RenderAllSearchLights, 0 to 3). So script9.cpp is a `/Yu` unit, like Timer,
  loadingscreen and AnimManager, and #4010's probe stays. s9p later explained how the original's header placed the
  constants
  ([the /Yu constant order](2026-11-26-1438-under-yu-a-units-own-static-consts-come-out-in-definition-order-and-precompiled-ones-after-them-in-reverse-of-first-reference.md)).

Q1 was moot (#4178 closed #2799) and Q4 was done (#4177's SetRadarMarkerState).
