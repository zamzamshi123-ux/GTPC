# The open FAKEMATCH tags resisted every evidence source of the last passes, so what keeps them open is on cl's side

Family: tools

**Symptom:** a new evidence source has landed (a sweep, a table, a form rule), and the open FAKEMATCH tags look worth
going over again in case one of them now closes.

**Try:** run the source over the tags, but expect leads and sharper notes, not closures. tgrA and tgrB (no PR,
2026-11-23) re-tested every open tag. tgrA took the 62 below #2700 and tgrB the 42 from #2700 up, leaving out #3296 and
#3818. They checked each one against what had landed since its last test: icl's inlined call lines
([11-22-2235](2026-11-22-2235-libgtasas-inlined-call-lines-place-statements-line-diff-cant-and-icls-kit-compares-them-for-every-function.md)),
cov's widened line-diff tables and inline-only shapes, the nol6 scan, the erf, and, fin and unr lists, and the form
rules of the last passes (chain stores, `&&` splits, flat counters, one-line ifs, loop heads, named constants from
columns, aud25's unused-local constructors). None closed. 96 issues got a re-test note (58 and 38). The kits are
`~/.cache/gtasa-pc/fm/tgr/A/` and `B/`, with the tables in `A-result.txt` and `B-result.txt` beside them.

The tags fall into three groups:

- **No evidence can reach them.** VC6 D3D9 code (skind3d9generic.c, d3d9raster.c, d3d9vertexdeclaration.c and so on) and
  PC-only code (the replay, CAEBankLoader) have no libGTASA twin.
- **Mobile edited the body** (an ME note), so libGTASA's rows and records describe another function.
- **The backed form is known and cl gives other bytes.** That's most of the rest. Re-run on today's tree, the trials are
  as far off as before: `CWeapon::TakePhotograph` (#1164) 4 bytes at +e5, `SpecialEntityCalcCollisionSteps` (#1162) 8 at
  +fd, `CHud::DrawCrossHairs` (#2197) 27 at +764, and `CHeli::ProcessControl` (#2518) still needs pad 5 or 6. #2933's
  DWARF scopes give `FindNearestObjectOfTypeSectorList` 65 bytes, DoSunGlare 242 and `RenderAllSearchLights` 15. crY had
  already shown that no symbol count changes most of these
  ([11-22-1155](2026-11-22-1155-no-header-count-gives-a-backed-form-pcs-bytes-most-tagged-functions-have-one-release-order.md)).

So what keeps the last group open is cl's: a temporary's C2 number, a bracket node, the x87 order of an inline. The next
step is compiler work on those sites, not another evidence sweep. A sweep can still sharpen a tag:

- #1640's orien: the rows back Android's aggregate initialiser
  ([11-23-0230](2026-11-23-0230-one-row-at-a-declared-names-column-for-several-element-stores-is-an-aggregate-initialiser.md)).
- #2504's Radar sites: rows 3117:31 (SetupRadarRect) and 3294:31 (GetTextureCorners) put about 23 characters where ours
  has `11`.
- #3791's `ABORT_PRIORITY_*`: crX prices the DWARF enum in Task.h at +4. That breaks PedGroup 5f8180, Camera 51a740 and
  EventHandler 4c2610, so it needs a backed -4 (or +60) in those units, found by dod2's group search
  ([11-19-2311](2026-11-19-2311-a-count-payment-is-a-declaration-libgtasas-dwarf-has-and-no-libgtasa-unit-defines.md)).

Leads that aren't tags:

- TakePhotograph's `int32 i = pool.GetSize();` (icl, the same bytes on its own).
- SpecialEntityCalcCollisionSteps' rows 1118/1119 suggest the first two statements differ from Android's.
- `CRoadBlocks::CreateRoadBlockBetween2Points`' rows 705-707 store OurMat three to a line, and icl's sameline record at
  611 makes `if (DotProduct(...) < 0.0f) TowardPlayerUnit *= -1.0f;` one line.
