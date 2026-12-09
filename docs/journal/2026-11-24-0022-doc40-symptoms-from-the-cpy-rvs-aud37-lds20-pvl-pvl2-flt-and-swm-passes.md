# 2026-11-23: symptoms from the cpy, rvs, aud37, lds20, pvl, pvl2, flt and swm passes (doc40)

**Done:** I wrote up the rules from cpy #3979, rvs #3980, aud37 #3981, lds20 #3976, pvl #3975, pvl2 #3989 and flt
#3982, all merged, and from swm's sweep, which opened no PR. doc39's #3990 was still open, so I merged its branch first
and extended its files. Then I merged origin/main twice: a116e1676 (pvl2's #3989), and at the end dfa9bbb28. Almamu's
own passes (fmo2, fmo3, i3324, i3473, hdr, lnk6) are his to write up, so they aren't here.

I re-read every libGTASA row I cite with Android's `tools/lines.py --cols` (outputs in
`~/.cache/gtasa-pc/fm/doc40/lines/`), and every location list and DIE line with doc38's batch `bvloc.py`
(`vloc-all.txt`). `CTimer::Resume`'s `time` type (`uint64`) came from the DWARF dump itself. Android's Multiplier lines
and its `CVector vNewTarget, vDiff;` were checked with `git log -L` (its own drafting, not a PC-forms wave). Every line
of ours I cite is as it is on main dfa9bbb28.

New files:

- [11-23-2320, every C-style or named cast costs one symbol](../symptoms/2026-11-23-2320-every-c-style-or-named-cast-costs-its-unit-one-symbol-wherever-its-parsed-a-functional-cast-costs-none-and-libgtasas-conversion-column-shows-whether-the-cast-was-written.md)
  (tools): cpy's measured cast table, crX's `is_cast()` gap, the conversion-column test, CHandShaker's payment, and the
  General.h lead.
- [11-23-2320, a merged if-chain against a switch](../symptoms/2026-11-23-2320-a-merged-if-chain-keeps-its-first-compare-with-the-operands-load-at-the-conditions-column-a-switch-splits-the-two-and-line-0-for-the-later-compares-shows-neither.md)
  (flow): lds20's rule as swm corrected it, rvs's `||` jump table at the first `||`, and swm's three layout leads.
- [11-23-2320, an RV note whose premise is a form](../symptoms/2026-11-23-2320-an-rv-note-whose-premise-is-a-statement-form-holds-only-for-the-forms-tried-so-re-splice-it-with-the-dwarfs-type-and-both-senses-of-a-select.md)
  (flow): rvs's five removed notes, the select register, and the three that held.
- [11-23-2320, r15c can test a cheap `&&`'s second side first](../symptoms/2026-11-23-2320-r15c-can-test-the-second-side-of-a-cheap-and-first-so-read-the-source-order-from-the-and-columns-not-the-instructions.md)
  (order): CGameLogic::Update.
- [11-23-2320, constants through a constant local](../symptoms/2026-11-23-2320-cl-13-orders-a-float-expressions-constants-differently-when-one-comes-through-a-constant-local-so-a-backed-local-that-moves-them-is-a-tag-not-an-rv-note.md)
  (floats): lds20's Multiplier tag in CCam::Process.
- [11-23-2320, a parameter's location list](../symptoms/2026-11-23-2320-a-parameters-location-list-says-whether-the-original-reassigned-it-copied-it-or-only-reused-its-register.md)
  (locals): pvl's and pvl2's parameter rules.
- [11-23-2320, a sum before an inlined Sqrt](../symptoms/2026-11-23-2320-a-local-whose-range-starts-on-a-sum-just-before-an-inlined-sqrt-is-assigned-the-sum-and-then-its-root.md)
  (locals): pvl2's two PlaceMarkers.
- [11-23-2320, two same-name DIEs](../symptoms/2026-11-23-2320-two-same-name-dies-one-of-them-in-an-inner-block-whose-row-sits-at-a-declarations-columns-are-a-shadowing-block-declaration.md)
  (locals): flt's AddPedAtAttractor and ControlSubTask.

Extended:

- 11-23-1635 (same-typed locals): the "one site's measurement" lines about `(float)nd` now give cpy's rule and link to
  it, and a paragraph on pvl2's nTop/nBottom swap, which shows as two crossed lists.
- 11-22-1158 (declaration costs): the "cast 1" cell says which casts and links to cpy's table.
- 11-23-0656 (implicit conversions): an explicit cast's conversion is at its operand too.
- 11-21-0532 (DWARF types): Resume's `uint64`, where a `UInt32` trial had ruled the form out.
- 11-23-1432 (constant initialisers): a fifth round, with flt's instruction-matched range starts in mobile bodies,
  Heli's and CarGetIn's exact lists, lds20's BytesRead, and flt's FlyAIPlane lead.
- 11-23-1817 (a row on a local's DWARF line): flt's fWheelRatioDiff and taskPtr.
- 11-19-2311 (a region a tab deeper): aud37's StreamRequiredAnims, an early return against a wrapping `if (!x)`.
- 11-19-2311 (mixed whitespace): aud37's relative-column test in CShadowCamera::Create.
- 11-19-1233 (nested macros): lds20's DN destructor loads and stores through one-column macros.
- 11-23-1635 (switch keyword's column): lds20 settled the EXECUTIVE/POORFAMILY lead as an if-chain, and a link to the
  merged-chain file.

**Learned:**

- No doc line said that line 0 alone tells a merged if-chain from a switch. lds20's wording ("the rest on line 0") was
  only in its PR body and result file, so the new file states swm's correction from the start: a real switch also puts
  its later compares on line 0 (all 354 of swm's groups), and only the first compare's place against the load decides.
- flt's VehicleDamage sizes, "3764 vs 3860", don't say which is which. libGTASA's body runs from 551500 to 552410, so
  it is the 3,860-byte one and the splice is 3,764. Bike::ProcessAI's libGTASA body is 1,504 bytes against the splice's
  1,512.
- flt's result calls b7fa1ca Android's "first draft" of the vDiff line. Its subject is the second pass of the file.
  Either way it's Android's own drafting, so I wrote that.
- Merging main moved lines under many cites, in doc39's text and in mine. I re-pointed every cite in the files doc39
  or I touched, mapping each line through a diff of the two trees (`~/.cache/gtasa-pc/fm/doc40/kit/repoint.py`), and
  checked by hand the ones whose line had changed: Events.cpp's `operator new` is now 4040-4041 and
  GetSpareHasslePosId's `testBits`/`res` 1848-1849. Both were already off before this pass.
- Three leads I first wrote as open had landed by the second merge: gnr (#4004) found General.h's int
  `GetRandomNumberInRange` cast backed, the opposite of cpy's lead (the header is one tab in, and the cast-free text
  makes the add a float one), aud38 (#3993) dropped FlyAIPlane's second `HeightDiff = 50.0f;`, and lds21 (#4000) made
  PlayerControlZelda's jump test one `if`. The files say so. cro5 (#3996) extended flt's instruction matching, and is
  for the next pass.

**Decided:**

- cpy's table is a new file, not a row in 11-22-1158. It holds a measurement, a column test and a payment, and the
  table cell now points to it. rol3's paragraph keeps its own measurement and links to the rule.
- rvs's `&&` reordering got its own file (order) and its other rules one file (flow), as the families differ. Its `||`
  jump table went into the merged-chain file, where the same layout rule covers it.
- The early-return rule went into the wrapping-block file, which already has the depth argument it refines. The
  relative-column rule went into the mixed-whitespace file.

**Next:** for the next docs pass, our PRs merged after #3989: aud38 #3993, cro5 #3996, lds21 #4000, aud39 #4002, gnr
#4004 and lcl #4008, among others.
