# 2026-11-30: CPathNode's list accessors after CPathFind's class, as libGTASA's DWARF defines them (#4475)

**Done:** pathfind.obj's three copies out of order are in place. Those are CPathNode::SetCoors, CPathFind() and
FindHashValue at 44cf40-44cf90, 3 of #4475's 48. pathfind.h now declares GetPrevious, GetNext, SetPrevious and SetNext
in CPathNode and defines them after CPathFind's class.

Their 6 symbols are paid in the same header. CNodeAddress's operator<=, operator> and operator>= declarations are left
out: no libGTASA unit defines them, PC has no copy and nothing calls them. Measured on main 3cf6d9c2c:

| | main | this |
|-|-|-|
| build | `matches` | `matches` (normal exe too), twice |
| copies out of order (cen6 on the LINK 7 maps) | 48 in 18 objects | **45** in 17 |
| own functions out of place | 0 | 0 |
| LINK 7 image (`--link-only --link7`) | 4,277 bytes differ | **4,140** |
| strict | | 19,959 byte-exact of 20,759, 0 SUSPECT |
| `.bss` (bssdump) | | 0 of 1,036 objects differ |

try-func --all gives 0 failed, `--nonmatching` builds, data coverage is 0x0 of 0xc3, pairreg fixes 1 pair and
reverses none, and no non-`.text` symbol moves. objcmp finds section changes only in pathfind.obj.
`count-windows.py --shifts -2:2 --check config/count-windows.csv` passes on 3cf6d9c2c and again after merging
5fea89bfc (#4648). Every window is at least main's, and 55a780 is now -0..+2.

**Learned:**
- libGTASA's arm64 DWARF has CPathNode's four accessors as two DIEs each:
  - a declaration in the class (pathfind.h:300-303);
  - a definition DIE with DW_AT_specification and decl_line 684, 686, 688 and 690. It has no decl_file of its own, so
    the file is the declaration's, pathfind.h. That's after CPathFind's class (:387-661).
- #4436 (fpc's FAKEMATCH form, closed) read the DWARF as "in class". Only the declarations are in the class. So the
  out-of-class form is the DWARF's text, not an invented one.
- In the class, the four bodies are parsed ahead of SetCoors and come out first. After CPathFind's class they come
  after FindHashValue and ahead of CMaths::RecipSqrt's `.pch` copy, as in the original's run (44cfa0-44cfd0).
- Out of class they cost 6 symbols at every key after pathfind.h. Every count-fragile unit reads it through
  Vehicle.h -> autopilot.h. Stats' 55a780 and PedGroup's 5f8180 differ in the link, as fpc found.
- The three operator declarations are 2 symbols each (a body-less member is 1 plus its parameter). Without them every
  key is back at main's number: il-dump of Stats.cpp and PedGroup.cpp shows every global at shift 0 except the four
  accessors themselves.

**Decided:** the payment is the declarations libGTASA has and PC can't use, as wid's in FileLoader.h/font.h and
#4566's CCam::PrintMode. The header says what they pay for.

**Next:** the other 45 copies are in #4475's census (cen12).
