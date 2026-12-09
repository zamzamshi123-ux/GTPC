# Comparing a function's locals with libGTASA's DWARF checks a numbering pad, and pad names are member names while const-0 loop counters are clang 5 artefacts

Family: tools

**Symptom:** a cl 13 numbering pad or probe is tagged, and you want to know whether the original's text had a local
or a block the pad could stand for: a local mobile dropped, a pad that is really a DWARF-declared local, or a
compiled-out flag libGTASA's DWARF keeps as a const 0
([11-27-0130](2026-11-27-0130-cl-13-drops-a-dead-blocks-string-literals-unless-its-flag-is-a-global-and-libgtasas-dwarf-keeps-a-const-0-local-flag-so-look-there-for-a-compiled-out-block.md)).

**Try:** dump the function's DWARF locals as a tree and compare item by item. dwl (round 8, 2026-11-27, no PR; zsrv's
scratch `fm/dwl/k8/fdie.py MANGLED` prints the concrete subprogram DIE, through DW_AT_specification for members: names,
types, decl_lines, const values, location heads, lexical blocks and inlined calls) checked the six numbering tags.
Line numbers below are libGTASA's DWARF decl_lines.

- **#2104 PickNextNodeToFollowPath** (main's carctrl.cpp:4423): the DWARF's locals (Link, FromNode and CurrNode,
  LanesToChooseFrom, the four Dir values, the two lane offsets, and a block with pNode at 6216) are exactly Android's
  text, and main has all of them with the same types, scopes and order. The pad's eleven names (NumPathNodes, Rand,
  SpecialFunction, ...) aren't DWARF locals: they are member names. Link's const 0 is clang 5's loop-counter artefact:
  it shows on every carctrl loop counter (C, NeighLoop, Tries ...), and Link is used in both texts.
- **#2881 FlyingControl** (main's Vehicle.cpp:2334): the same 61 names, types, blocks and order as main, plus main's
  bDebug (the tag at :2890), which isn't a DWARF name. bInAir's const 0 is a used local in both texts (set by the wheel
  ratio test, read by `bInAir ||`, main's Vehicle.cpp:2458-2467) that clang folded into the branch. clang 5 puts static
  locals at function scope.
- **#2970 PrintMap** (main's Frontend.cpp:1561): libGTASA's is a stub, and its code is in mobile's Menu_MapRender.
  Every DWARF local main lacks is in mobile-only code (the widget, the zone mask, the three-column legend, the cursor).
  max_n and max_w's const 0 are mobile's `= 0`. The DWARF's declaration placement (`Int32 i, j;` ahead of xxx, the
  statics after yyy, the legend's own `Int32 i`) is code-neutral: with the probe it matches, without it the bare
  bytes. Moving the statics changes their mangled scope number (`?1??` to `?BI@??`), which the exe can't show.
- **#2721 TestSphereTriangle**: libGTASA's is another algorithm, so its DWARF says nothing about PC's body. PC's body is
  ProcessSphereTriangle's (main's Collision.cpp:1942-1943 says so), whose DWARF has three locals main's
  TestSphereTriangle lacks, vecFinalPoint, fFinalDistanceSqr and vecNormal, which only feed the colpoint.
- **#2748 and #2781** (replay.cpp): PC-only. libGTASA's replay.cpp CU holds only libc++ and libc declarations, and no
  CReplay or CPacket type is in the DWARF.

So on all six the DWARF has no PC-code local main lacks, no pad is named like a DWARF local, and no DWARF const-0 flag
sits at a site: the lever is ruled out. The one lead is #2721's. Main's TestSphereTriangle with the colpoint's work left
in, dead, measured against the bare text (both debug blocks gone: 782 bytes at +222):

| bare text plus | bytes off | c0 |
|-|-|-|
| nothing | 782 at +222 | 426 (14 pools) |
| vecFinalPoint and its copies in every case | 796 at +222 | 502 (16) |
| and `float fFinalDistanceSqr = CMaths::Sqr(fFinalDistance);`, unused | 22 at +222 | 504 |
| and Process's `CMaths::Sqrt(fToLineDist * fToLineDist + CMaths::Sqr(fDistanceToPlane))` in the three arms | 13 at +222 | 507 (16) |
| main's two debug blocks instead | 0 | 519 (17) |

At 13 bytes only the two `vec` dot products (fCoorPointA and B) load their terms the other way round, and about six
more early temporaries would open the 17th pool that main's blocks open. A dead `CVector vecNormal =
sphere.m_vecCentre - vecFinalPoint;` changes the code (863 at +1aa). It is still dead code under any reading, so it
can't replace the tags: a tag swap, not a fix.
