# 2026-11-24: symptoms from the neg, aud40, mil, acx, lds22, opx2, mil2, cpy2, aud42, lds23, rnd and rfc passes (doc42)

**Done:** I wrote up the rules from our neg #4022, aud40 #4025, mil #4028, acx #4031, aud41 #4032 (its base
initializer was already in doc41's file; aud42 refines it), lds22 #4034, opx2 #4037, mil2 #4042, cpy2 #4043, aud42
#4047 and lds23 #4048, from rnd's #4049, and from rfc, which opened no PR but fixed the splice
kit. Almamu's own passes (fma's ruling conversions, fin's link7) aren't here. The branch started from main 4365b7fd8,
and origin/main dbc567ae3 is merged in (#4049 to #4052). lds24's #4051, sjc's #4050 and cln's #4052 landed too late
for this pass; only lds24's landing of opx2's leads is mentioned.

I re-read every libGTASA row I cite with Android's `tools/lines.py --cols` (outputs in
`~/.cache/gtasa-pc/fm/doc42/lines/`) and every location list, constant and DIE with doc38's `bvloc.py`. Constructor
decl lines and the Trailer constants came from the DWARF dump itself, and the one inlined `CTaskSimpleStandStill`
copy I cite was found with `llvm-addr2line -i`. Every line of ours I cite is as it is on main dbc567ae3. In the files
doc41 had re-pointed to f59f53209, the older cites were moved with doc41's `repoint2.py`, and my own new cites were
kept out of it. Two it couldn't map (comment blocks that fma's ruling commits changed) I moved by hand. After merging
dbc567ae3, every cite in the touched files was moved again from 4365b7fd8, and rnd's landed lines were checked.

New files:

- [11-24-0551, GetRandomNumberInRange's min and max](../symptoms/2026-11-24-0551-libgtasas-dwarf-gives-each-inlined-getrandomnumberinrange-its-min-and-max-so-a-constant-folded-into-min-was-added-outside-and-the-adds-row-gives-the-form.md)
  (calls): acx's `+` rows inside the inline against the main file, and rnd's DWARF constants, with the MIN case.
- [11-24-0551, inlined constructors' call lines](../symptoms/2026-11-24-0551-an-inlined-constructors-call-line-shows-how-a-constructor-was-written-decl-plus-0-is-an-implicit-base-a-list-line-an-explicit-one-and-a-same-class-init-at-decl-plus-2-a-body-of-init.md)
  (classes): aud42's decl+0 and decl+1 bases, mil2's `{ Init(); }`, implicit member inits, and the merged store's line.
- [11-24-0551, a second column anchor](../symptoms/2026-11-24-0551-a-row-after-the-swapped-expression-bounds-the-right-operands-room-a-relational-flip-can-change-clangs-bytes-and-a-large-constant-offset-is-a-second-statement-or-a-chained-assignment.md)
  (order): opx2's room-after, sister lines, two statements per line, the chained assignment and the refuted flip.
- [11-24-0551, relative key moves](../symptoms/2026-11-24-0551-a-form-that-moves-no-count-key-can-still-need-a-payment-between-two-keys-and-a-sib-order-that-survives-every-shift-isnt-a-count-block.md)
  (tools): cpy2's DirX/DirY and bPoliceChaseCreated measurements.

Extended:

- 11-24-0257 (`!f()` against `== 0`): neg's plain-operand rule, the `||` columns, a returned compare, and pairing
  rows in both directions.
- 11-24-0257 (mem-initializer lists): mil's signature-line lists, the leaf constructor's `{`, the neighbour rule.
- 11-20-0715 (statics before the formals): aud40's `cutsceneImageId`.
- 11-19-2311 (the splice test): the splx/splxf fallbacks to HEAD, rfc's splx2.py, body-only splices, and acx's
  Android-text-first rule and rnd's two-definition splice.
- 11-19-2311 (a region a tab deeper): lds22's dropped variable-less block and the `if(` pin.
- 11-24-0257 (DWARF locals): lds22's Clone `pTask`, GetPrice's `price`, `pObj`, and lds23's `f2`.
- 11-23-1237 (getter against member read): lds23's GetWheelScale, a load with no row and line-0 copies.
- 11-24-0257 (row pairs): the wheel-scale calls' later form, opx2's link and aud42's pair-by-offset warning.
- 11-23-0659 (brackets): lds23's IsRadioOn, where the condition-start rows sit on the first test's `(`.
- 11-23-2320 (casts): cpy2's six header-inline casts.
- 11-23-1012 (MIN/MAX columns): a macro argument's order can't be read.

Under the maintainer's 2026-11-24 "Readable is enough" ruling, I added one line to each symptoms file I found that
gives a tag for a readable form contradicted by libGTASA as the rule (14 files, plus four of the files above). The
line says such tags are history and the evidence is a way to read the original. The old text is left as it was.

**Learned:**

- lds23's "217:55" for Planes isn't libGTASA's line number. The line is Planes.cpp:853, with :38/:40, :55, :56 and
  :76, and I cite it that way. lds23's IsRadioOn "14:5/18:5" are code offsets: 0x14 is 1211:5 and 0x18 a line-0 row
  at column 5.
- aud42's "891:4 and 68:3" aren't libGTASA's line numbers (they look like the splice file's).
  libGTASA has the base calls at 1671:4
  (SitDownThenIdleThenStandUp, decl 1670) and 1801:3 (EnterCar, decl 1799), and the file uses those.
- In the inlined StandStill copy I checked, the merged `strh` is on m_bForever's line 84, as mil2's rule says.
  CTaskComplexReactToAttack's list has one `strd` for two members at 4914, which I didn't map to members.
- The ProcessPlayerJet range that rfc's proper splices are compared with starts at +0xe6 in libGTASA, not doc41's
  +0x3a0, which belongs to another function.

**Next:** sjc's #4050, lds24's #4051 and cln's #4052, and whatever our passes land next.
