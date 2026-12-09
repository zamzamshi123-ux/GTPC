# cl 13 writes an implicit destructor's copy at the first global of its type, and a constructor needing a generated helper waits to the end of pass 1

Family: classes

**Symptom:** an implicit member's copy (a destructor, `??_G`, `??_E`) comes out away from the original's place, and
[11-26-1001](2026-11-26-1001-cl-13s-holds-forward-calls-hold-callers-an-implicit-member-holds-its-first-user-once-per-constructor-link-and-pass-mates-come-out-in-definition-order.md)'s
R1-R8 don't place it, because its first user is a global, not a function. Placeable.obj had `~CMatrixLinkList` at
54e8f0 where the original has it at 54eb70, and Events.obj had `??_GCEventKnockOffBike` at 4b5f90, not 4b63a0. Some
globals' user-declared constructors come out late (CWeaponInfo, CPointList, watercannon's 4, CAEPoliceScanner).

**Try:** add these rules, from imp's black boxes and aud115's (the real cl 13 with `/O2 /Gy /GX /MT /J`, zsrv's scratch
`fm/imp/t2/g1.cpp`, `g2.cpp` and `fm/aud115/t`, g3a-g5):
- **R9. An implicit destructor's copy comes out at the first global of its type, once.** It's written where that
  global is defined, between the functions around the definition (g2's array, g3c's single global); a later global
  of the same type adds no copy (g5). A user-declared in-class constructor or destructor instead comes out at the
  class definition's place (g5: a class after f0 has its copies after f0), as R1 says.
- **R10. A user-declared constructor waits to the end of pass 1 when it needs a compiler-generated helper:** an
  implicit member's constructor (g1, g3b, g3d, and g4b with a user destructor), or `??_H`, the vector constructor
  iterator, for a member array even when the element's constructor is user-declared (g3a: `M2(){}` with `M2 m[3]`).
  A held function after it then comes out after it. A non-array member with a user-declared constructor doesn't make
  it wait (g4d, g3c's EJ), and neither do trivial members (g4a, g4c, g4e).

So an implicit destructor's copy names where the original defined the global. #4277 (imp) moved Placeable.cpp's
`CMatrixLinkList gMatrixList;` to right after GetNumUsed2 (main's Placeable.cpp:121; libGTASA's variable and
`__cxx_global_var_init.1` both at libGTASA's Placeable.cpp:164, after GetNumUsed2 :152), and `~CMatrixLinkList`
(DW_AT_artificial in libGTASA) came out at 54eb70. It moved Events.cpp's CEventKnockOffBike copy constructor to between
the second constructor and `operator=` (main's Events.cpp:2989, libGTASA's :5199): the default constructor then makes
the first vtable store, and `??_G` anchors there at 4b63a0; the copy constructor itself still waits (it calls From)
and stays at 4b4a50. seq3 502 → 500 on c61b535f4, 2 pairs fixed and 0 reversed, and 27 `.text` symbols newly at their
original addresses (aud115, #3750 7226070753). Nothing outside `.text` moved: 0 of 12864 symbols, and Placeable.obj's
and Events.obj's data, `.xdata$x`, `.CRT$XCU` and `_$E` bodies are byte-identical. The original's XCU table at 8a4a80
still constructs gDummyMatrix (b74240), then gMatrixList (b74288), as ours does.

- R10 explains a late global constructor only if ours has a generated helper the original didn't need. That's a lead,
  not checked class by class.
- **A misplaced-looking copy can be misnamed.** Collision.obj's four implicit constructors at 4119c0, 414d60, 417f00 and
  417f10 are all `8b c1 c3` (`mov eax, ecx; ret`) and 13 nops, with no relocation, so config/matched's names for them are
  a guess, as in [11-27-1700](2026-11-27-1700-a-byte-identical-copy-nothing-calls-by-name-is-misnamed-not-misplaced-so-name-it-by-cls-emission-order.md).
  Named in our emission order (4119c0 `??0CColLine`, 414d60 `??0CStoredCollPoly`, 417f00 `??0CColSphere`, 417f10
  `??0CColBox`), three are at the original's address by name already: our LINK 7 emits CStoredCollPoly at 414d60,
  CColSphere at 417f00 and CColBox at 417f10. CColLine's lands at 4119f0, since Collision.obj's head (Sqr, `??YCVector`,
  CColLine, ...) differs from the original's (Sqr, the copy, `??K` at 4119d0). The rename is the maintainer's
  (config/matched); the bytes are in place either way.
- A lead from imp: fluff.h's `~CEscalator() {}` (fluff.h:114) is DW_AT_artificial in libGTASA. As an implicit
  destructor its copy would come out at `CEscalators::aArray`'s definition (R9; fluff.h:124 declares it); the original's head order is CEscalator() then
  ~CEscalator. It's a member removal, untried, and Init_overlay is one of fluff.h's six readers.
