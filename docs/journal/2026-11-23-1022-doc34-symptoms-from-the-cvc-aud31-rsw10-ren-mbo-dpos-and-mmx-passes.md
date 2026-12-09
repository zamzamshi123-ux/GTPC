# 2026-11-23: symptoms from the cvc, aud31, rsw10, ren, mbo, dpos and mmx passes (doc34)

**Done:** I wrote up the rules from cvc #3911, aud31 #3919, rsw10 #3917, ren #3920, mbo #3922, dpos #3925 and mmx
#3928 that no symptoms file had yet. I re-read every libGTASA row I cite with `tools/lines.py --cols` in
../gtasa-android, and every DWARF line with `llvm-dwarfdump`: Slerp's `fAlpha`/`fBeta` (258),
RenderHeliRotorAlphaCB's 1109-1113, FindNearestAvailableDestination's 635/636. Our own lines are cited as they are on
main 5af605d2c, with #3928 merged.

New files:

- order: [11-23-1012, a one-column macro's operand order shows only in which lines keep rows](../symptoms/2026-11-23-1012-a-one-column-macros-operand-order-shows-only-in-which-lines-keep-rows-and-a-ternary-macros-arm-order-in-its-conditional-moves-condition-code.md).
  It holds rsw10's tail-merge rule (the 51A740 fix), mbo's 33-macro sweep, and the evidence that MIN/MAX's compare and
  arms show in rows. It adds mmx's reading of ProcessPlayerHeli's `it gt`/`it lt` moves (7230:16, 7238:16) and the
  splice-prelude caveat.
- calls: [11-23-1012, libGTASA's columns tell a MIN/MAX macro from an inline CMaths call or a written-out ternary](../symptoms/2026-11-23-1012-libgtasas-columns-tell-a-min-max-macro-from-an-inline-cmaths-call-or-a-written-out-ternary-and-cl-13-gave-the-inline-the-macros-bytes-at-fourteen-sites.md).
  This is mmx's file: the three spellings, the 24 sites, and the 14 sites where an inlined `CMaths::Min`/`Max` had the
  macro's bytes. It also links the 11-14 measurement where it didn't.
- locals: [11-23-1015, pair a local with a differently named DWARF local](../symptoms/2026-11-23-1015-pair-a-local-with-a-differently-named-dwarf-local-by-declaration-line-block-type-and-the-use-rows-columns-and-rename-only-where-one-candidate-is-left.md).
  This is ren's four-way pairing. It records dpos's doubt about AllocateChannels and how dpos2 (#3929) resolved it
  from the DIE's register range.
- locals: [11-23-1015, declare locals in the order and place the decl lines and scopes show](../symptoms/2026-11-23-1015-declare-locals-in-the-order-and-place-libgtasas-decl-lines-and-scopes-show-not-in-the-die-order-of-a-one-line-declaration.md).
  This is dpos's file: 14 functions with the same bytes, the one-line declarator DIE order, and the size test for
  initialisers.

Extended rather than duplicated:

- 11-23-0656 (doc33's conversion anchors) gets cvc's rules. An explicit cast's conversion sits at the operand, never at
  its bracket, so a cast shows only as a shift. It also gets the three load columns, `w * 2.0f` as a `vadd` at the
  `*`, six of the landed sites with their rows, and the tally of opo's 152 rows.
- 11-23-0659 (brackets) gets aud31's rule to pin the depth from a neighbouring row, with the script.cpp comment as the
  example, and ProcessOpenDoor's five single-column leads. aud31 had already fixed this file's `&&` wording in #3919,
  so it needed nothing more.
- 11-23-0422 (cites) gets the note that our own lines go stale between writing and merging.
- 11-16-0431 (lerp macros), 11-20-0710 (one-line declarations) and 11-20-1050 (renames) each get a line that links
  the new files.

**Learned:** two of the cites in the result files had already moved on main. cvc's `CBulletTraces::Render`
(specialfx.cpp 1318) is now 1488, and the `UNK_MACRO_51A740` define, at Camera.cpp:485 in lds16's time, is now at :142.
The reorder PRs move whole functions, so cite our lines from the main you merge onto. RenderHeliRotorAlphaCB's DIEs
are listed pFrame first, not in line order, which also shows that DIE order says little.

**Decided:** cvc's macro-column rule (every token of a macro, its argument included, at the name) is 11-23-0230's
rule, so 0656 only links it. I put mmx's condition-code rule in the macro-body file, not in the MIN/MAX file, since it
settles the body's arm order, which is the same question mbo asked. The MIN/MAX file is about spellings.

**Next:** FindNearestAvailableDestination's
initialisers need a spelling that fits both the lines and the 184 bytes. cvc's ambiguous-cast leads (PostEffects 280,
zonecull, fxEmitter, InteriorShop) need a second source.
