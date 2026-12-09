# 2026-11-16: zsrv's tag removals and added locals checked against the DWARF (tagaudit)

**Done:** an audit of zsrv's merged PRs #2280-#2743 against [workarounds](../decompiling.md#workarounds): "without a
DWARF local, the asm alone isn't evidence for one", and every invented part is tagged. It checked every FAKEMATCH line
those PRs removed (42 PRs), every local they added to a matched function (130 declarations, each looked up in libGTASA's
DWARF with `tools/locals.py`), and tonight's matches (#2600 on). The full table, with a verdict per site, is in
`~/.cache/gtasa-pc/nearmiss/tag-audit.txt`. Seven sites get their tag back, with no code change:

- `CMenuManager::DrawContollerScreenExtraText` (57d8d0): ComboColour (#2387). #2629 dropped its tag because the asm
  reads the colour from a slot, which a named object gives. The DWARF has only ErrText there.
- `pluginEnvMatCopyConstructorCB` (5d9600) and `pluginEnvAtmCopyConstructorCB` (5d9780): pNew (#2387). The DWARF has
  ppSrcData, ppDstData, pSrcData and pDstData at function level, but no pNew. Android assigns New() to pDstData.
- `CStats::DecrementStat` (559fa0): fNew (#2387). It's not in the DWARF, and row 378's `=` is at column 26, which is
  `StatTypesFloat[index] = CMaths::Max(...)`, the int arm's form. That was older work (#169), found on the way.
- `CPlane::ProcessControlInputs` (6cadd0): fSteerMult (#2387), from PR #2084's x87-depth rule. Not in the DWARF.
- `CBrightLights::Render` (7241c0): #2601's bracket round X's whole right-hand side (#2206). A bracket round a whole
  right-hand side leaves no column, so the rows allow it but can't back it.
- `_rwD3D9ImageFindFormat` (7ffff0): #2694 replaced #2667's `(void)height;` with height read first and alphaBits zeroed
  after the reads. The comment says that order was chosen for VC6's numbering, so it's a different invented form, and
  the tag goes back (#2667).

**Learned:** most removals were backed: the DWARF lists the local (pGeom, spaces, Shad1/Shad2, color/f, vecWaterJet and
the other boat locals, pToLoad), or the text went back to Android's. The earlier audits (#2621, #2640) used an "ALLOWED"
verdict, meaning the rows can't tell. Under the written policy, ALLOWED isn't backing, and two of their ALLOWED rows
(ComboColour, the 7241c0 bracket) are tagged now.

**Decided:** PC-only code has no DWARF that could list a local: the D3D9 driver, AEBankLoader, PC-only blocks such as
70fae0/710310, and RW files libGTASA doesn't have. Those sites stay untagged as before, and the audit file lists them
for the maintainer. They include #2639's `if (numRLE > 0)` guard, whose PR asked for a judgement.

**Next:** older locals that cite symptom 0008 or #2084 (before #2280) weren't swept. `checkdecls.py` in
`.wt/tagaudit/build/tagaudit/` does it given the PR list.
