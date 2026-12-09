# 2026-11-15: IsEnvirinmentMappingSupprted matches with #2636's dead join, as FAKEMATCH #2637 (acc5d89)

**Done:** 5d8980 `IsEnvirinmentMappingSupprted` is accepted with the form #2636 recorded in its draft comment: the last
arm is `RwBool r = (bool8)(ShadeCaps >> 9); bool bDebug = false; if (bDebug) r = FALSE; return r & 1;`. The dead
second def puts the `& 1` behind a join at the demanded-bits pass (docs/symptoms/2026-11-15-1257-*), so the original's
`movzx eax, al` stays. The function is PC only (no libGTASA rows), so nothing backs that text: FAKEMATCH #2637, taken
the same way as #2631 and #2610.

- The `else` around the last arm matters: without it the movzx is kept but cross-jumping keeps the last `return FALSE`
  copy instead of the count test's (the layout s24 found), 0x10 bytes off.
- The made-up struct and the `ok` flag from earlier drafts stay as they were; the comment says so. The draft's long
  history went with the `#ifdef` and is in git history.
- Checks: `build.py` matches; `try-func --all` 0 failed; `build.py --nonmatching` builds; check-relocation shows only the
  9 known Radar bytes.
