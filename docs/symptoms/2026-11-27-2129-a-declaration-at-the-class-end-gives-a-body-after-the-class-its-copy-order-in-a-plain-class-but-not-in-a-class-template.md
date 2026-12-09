# A declaration at the class end gives a body after the class its copy order in a plain class, but not in a class template

Family: calls

**Symptom:** a class's inline copies come out in the original's order but for a few members whose copies the original
has after all the class's other in-class bodies. libGTASA's DWARF declares those members among the others and defines
their bodies after the class: a specification DIE with a decl_line and no decl_file, so in the same header, as
[11-27-1530](2026-11-27-1530-cl-13-writes-a-class-templates-copies-in-rounds-each-rounds-in-class-bodies-ahead-of-its-after-class-bodies-so-where-a-body-is-decides-its-place.md)
reads them. CBaseModelInfo's SetModelName, IsVisibleFromDistance and IncreaseAlpha are declared at libGTASA's
BaseModelInfo.h:82, :94 and :98 and defined at :189, :204 and :213, after the class's `};`. Writing them the same way
in ours, declarations in place and `inline` bodies after the class, costs about +5 symbols in every BaseModelInfo.h
reader (1 per body moved out and 1 per parameter, tpl's count): aud116 built it on a3bb11958 and it doesn't match,
with 16 bytes different in 51a740 (CCam::Process_DW_HeliChaseCam, 4), 55a780 (CStats::ConstructStatLine, 3) and
5f8180 (AllocateDefaultTask, 9). Camera is at -12..+0, Stats at -8..+0 and PedGroup at -4..+1, so there's no room.

**Try:** in a class that isn't a template, keep the bodies in the class and move them to its end. cl 13 writes a
non-template copy where its body is parsed, and an in-class body is parsed at the closing brace in declaration order,
so the class end and "just after `};`" are the same point. aud116's black boxes on the real cl 13 (`/O2 /Gy /GX /MT /J`,
zsrv's scratch `fm/aud116/t`), each pair one class written both ways, with the COMDATs in the object's order:

| test | source | `.text` order |
|-|-|-|
| t1 | A: f1, `g();`, f2 in the class, `inline int A::g()` after it; B: h; `use` calls g, h, f2, f1 | f1, f2, g, h, use |
| t2 | t1 with g's body at A's end | f1, f2, g, h, use |
| t3, t4 | A as t1 with C: k after it; `use` calls k, g, f1 | f1, g, k, use (both) |
| t5, t6 | t3's classes; g's only caller is another function, `use1` | f1, g, k, use1, use2 (both) |
| t7 | A with f2 calling `g()`, then D: m, then `inline int A::g()` | f1, m, g, f2, use |
| t8, t9 | t7's A with g's body at A's end (t8), or after A with D after it (t9) | f1, g, m, f2, use (both) |

The two forms differ only when another class's called inline body sits between `};` and the out-of-class body (t7
against t8). Nothing does in BaseModelInfo.h, so #4281 (hdr2) put the three declarations, with their bodies, at
CBaseModelInfo's end (main's BaseModelInfo.h:176-189). Entity.cpp's IncreaseAlpha 532900, AtomicModelInfo.cpp's
IsVisibleFromDistance 4c4310 and streaming.cpp's SetModelName 406e30 then come out where the original has them, with
no symbol added. hdr2's `kit/classfit.py` scores a class's adjacent original copy pairs against our member order and
against libGTASA's body order (the in-class decl line, or the after-class definition line + 100000), as pairs in order
/ out of order: CPedIntelligence 38/3 against 39/2, CBaseModelInfo 25/3 against 27/1, CPad 69/1 against 68/0. hdr2
moved only the pairs both agree on.

- **It's a stand-in for the copy order, not the text.** A reader of our class sees a declaration order the DWARF
  contradicts. aud116 (#3750 7227840307) would accept it untagged under the 2026-11-24 "readable is enough" ruling, as
  a declaration order is a readable form, with the comment saying where libGTASA has the declarations and the bodies
  (BaseModelInfo.h:176-180). The maintainer hasn't ruled on it.
- **Not in a class template.** There, which side of the brace a body is on decides its phase in each round, across all
  the round's classes (11-27-1530's R1 and R2). By that file's test f, P<float>'s and P<int>'s in-class A and B come out
  ahead of either one's after-class C and D, so a body moved to a template's end would come out with the in-class phase,
  not after the other classes' in-class bodies. That follows from tpl's table; it wasn't measured separately here.
- **Check for declaration DIEs with no linkage name.** hdr2's scan (`kit/decls.py`) found no DIE for CSetPiece's
  constructor and placed it by the rows of `_GLOBAL__sub_I_setpieces.cpp` (libGTASA's setpieces.h:71). aud116 found the
  declaration DIE at libGTASA's setpieces.h:71 in both ABIs, with its body in the class: it has no `DW_AT_linkage_name`,
  so a scan keyed on linkage names misses it. Ours is at main's setpieces.h:91, and its copy at 4993c0, the original's.
- **The pathfind case is out of reach.** libGTASA defines CPathNode's GetPrevious, GetNext, SetPrevious and SetNext
  after CPathFind (libGTASA's pathfind.h:684-690), past another class's bodies, so the class end isn't the same point;
  moving them out of the class costs about +4 (hdr2's lead).

#4281 measured seq3 500 → 493 on 9de6d4ce6 (aud116), 7 pairs fixed and 0 reversed, objects at the original's address
755 → 757, 0 symbols new or lost, and LINK 7's 583 vtables equal to the original's slot by slot.
