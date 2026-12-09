# libGTASA's definition DIEs say where a body sits apart from where it's declared, and most pairs with no single DWARF line were overloads or folded constructors

Family: tools

**Symptom:** two inline copies of one class come out in the reverse of the original's order, and libGTASA's DWARF gives
one of them no single line. It has two or three declaration lines, or none, so it doesn't say which order the original
had. sml2's finder
([the inv.py file](2026-11-28-1157-inv-py-lists-a-classs-inline-copies-written-in-the-reverse-of-the-originals-order-and-checks-each-pair-against-libgtasas-dwarf.md))
left 24 such pairs on main 7c3740ae2. It's tempting to read every one as a body declared in the class and defined
after it.

**Try:** read the definition DIEs as well as the declarations. dfp's `fm/dfp/kit/defdie.py` takes every subprogram
DIE that has a `DW_AT_specification`, which is a definition of a declared member, with the definition's own
decl_file and decl_line, or `inclass` when it has none. A definition DIE with a line and no decl_file is in the
declaration's file. armv7 and arm64 agree on every row below (`t/def-armv7.tsv`, `t/def-arm64.tsv`). The 24 pairs
(#3750 [7238610437](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7238610437)):

| object | pair | what the definition DIEs say | outcome |
|-|-|-|-|
| IplStore | CRect, 2 | declared at libGTASA's Rect.h:23-39, only IsInvalid's body in the class (:39). The rest are defined after the class: the constructors at :47/:52/:60, Init :76, Add :84, `+=` :110, Grow :123, IsInside :134, DoesIntersect :151/:167, GetCentre :174, GetCenter :180 | **landed**, #4321 |
| pathfind | CPathNode SetCoors against Get/SetPrevious, Get/SetNext, 4 | SetCoors is in the class (:305). The four are defined at libGTASA's pathfind.h:684-690, after CPathFind | blocked by count |
| Physical | CColPoint SetNormal against GetSurfaceTypeA, GetPieceTypeA, GetPieceTypeB, 3 | all in the class. The two lines are SetNormal's two overloads (:79/:80). The only out-of-class body is operator=, in libGTASA's ColPoint.cpp | a `.pch` offset gap, 9,970 B (hld3) |
| Frontend | CMousePointerStateHelper Init and SetUpAndDownInverted against its constructor, 2 | the constructor is user-declared (libGTASA's Pad.h:71, not artificial) and has no definition DIE: its empty body inlined to nothing | a `.pch` offset gap (hld2) |
| fluff | CEscalator's constructor against ~CEscalator, 1 | libGTASA's destructor is artificial (its DIE is at the class's line, libGTASA's fluff.h:349). Ours declares `~CEscalator() {}` | an implicit member, so the fix would be a removal. Left |
| streaming | RequestAnimations against RemoveTxd, 1 | RemoveTxd has no DWARF name (ours is invented) | blocked stubs |
| watercannon, cover, WeaponInfo, AEAmbienceTrackManager, taskallocator | constructor against destructor, 1 each (taskallocator 2) | in the class, in our order. The constructors have no definition DIE (empty bodies) | holds: `.pch` gaps, implicit members' constructors (imp's g1), AEAmbience's forward call to Reset, taskallocator's unknown |
| AudioEngine | five entity constructor and destructor pairs | no lines | hld4's holds, #4320 |

So only CRect and CPathNode have bodies outside their class. The rest are overloads, or constructors clang folded
away so that no definition DIE was written, or holds.

- **CRect, the class-end stand-in.** The literal form, declarations in the class and `inline` bodies after it, breaks
  count windows (dfp's t1, Rect.h and pathfind.h together: Camera 51b120 and 51b850, EventHandler 4c2610 and PedGroup
  5f8180 differ). #4321 (9db0046b3) keeps the bodies in the class in libGTASA's definition order instead, by aud116's
  rule that a plain class's class end and "just after `};`" give the same copy order
  ([the class-end file](2026-11-27-2129-a-declaration-at-the-class-end-gives-a-body-after-the-class-its-copy-order-in-a-plain-class-but-not-in-a-class-template.md)).
  The comment at src/Game/Maths/Rect.h:15-17 says where libGTASA has them. IplStore.obj's CRect run now has the
  original's order (IsInvalid, CRect(float, float, float, float), Init, `+=`, Grow, IsInside), with 3 pairs fixed, 0
  reversed, seq3 300 unchanged, strict unchanged and every 64-shift map identical. The stand-in reads as a declaration
  order the DWARF contradicts, which is sum10's carried question C4 (#4281's case).
- **CPathNode, blocked by count.** The original's pathfind.obj fits the definition order exactly: SetCoors 44cf40,
  then ??0CPathFind 44cf80, FindHashValue 44cf90, then the four from 44cfa0 to 44cfd0. CPathFind's bodies sit between
  `};` and the four, so the class end isn't the same point. The out-of-class form alone (dfp's p1) breaks Stats 55a780
  (3 bytes) and PedGroup 5f8180 (9 bytes). From the maps, each body moved out of its class costs about +3, as #4054
  found (+3 out of class against +2 in class). Android keeps the four in the class. It waits on count room.
