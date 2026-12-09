# 2026-11-30: CVector2D's free operators as friends in the class, as libGTASA's DWARF has them (#4475)

**Done:** Radar.obj's copy out of order, `operator+(const CVector2D &, const CVector2D &)` (582780, one of #4475's 90),
is in place. Vector2D.h now defines DotProduct, unary `-`, `+`, `-`, both `*`, `/`, `==` and `!=` as friends inside
the class, after MagnitudeSqr and ahead of the member operators' bodies, instead of as inline functions after the
class. Normal's body is after the class, after Normalise's. Measured on main dc5b82de5:

| | main | this |
|-|-|-|
| build | `matches` | `matches` (normal exe too) |
| copies out of order (seq2 on the LINK 7 maps) | 90 in 26 objects | **89** in 25 (1 fixed, 0 new) |
| own functions out of place | 0 | 0 |
| LINK 7 image (`--link-only --link7`) | 6,261 bytes differ | **6,206** |
| `.bss` (bssdump) | | 0 of 473 objects differ |

`count-windows.py --shifts -2:2 --check config/count-windows.csv` passes with every window as main's.

**Learned:**
- libGTASA's arm64 DWARF puts the free functions' definition DIEs inside the class span (DotProduct :34 to `!=` :51)
  with no declaration of their own: in-class friend definitions (zsrv's `v2d`, #4475). The member operators' bodies are
  after the class there (`=` :79 to `/=` :119), so in the DWARF every friend body comes before every member operator's.
- A friend defined in the class costs no symbol against a namespace-scope inline (v2d's il-dump), so no count-fragile
  key moves. v2d placed the friends at the DWARF's lines, after our in-class member operators, which changes nothing.
  Placed ahead of the member operators' bodies, as the DWARF's bodies are ordered, `+` comes ahead of `/=` in Radar's
  run (582780, 5827a0), and no other object's rows change.
- The member operators stay in the class: out of it they cost 2 symbols each (v2d).

**Decided:** the friends' text is the DWARF's form; their place ahead of the member operators' bodies is the DWARF's
body order, said in the header's comment. Untagged.

**Next:** Vector2D.h's other copies (Ped's `+=`, entryexits' three) are not same-header order: see cen11's census.
