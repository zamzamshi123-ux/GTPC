# 2026-11-22: symptoms from the rsw6, erf, blk, cam2 and crY passes (doc24)

**Done:** wrote up the rules found since doc23 that no symptoms file had: rsw6 #3803, erf #3805, blk #3792 (re-priced),
cam2 #3806 and crY #3807, all merged. The branch is origin/main 7d6acca58, which also has tyc #3809 and erf2 #3811;
those two are cited where they settle or extend one of these rules, and aren't written up in full here. Claims were
checked against that tree, PR bodies and libGTASA's DWARF and rows (nol5's `dw.pickle` and `rows.pickle`, read by
`~/.cache/gtasa-pc/fm/doc24/tree.py`): AddExplosion's three `dist` DIEs (341 and 471 `const float`, no location; 941
`float`, located) and row 941's columns 36 and 73; SetPursuitCop's block (`i` 1180 from 0x4229fc, right after the
test's branch) and row 1167's columns 6 and 5; AllocateMatrix's function-scope `pLink` and row 548's one column;
CreateAssociations(const char *)'s loop-body block; the blocks of IntersectEdge, GetAlpha(CEntity *) and
CreateNextSubTask. tools/line-diff.py:182 takes any operator, as rsw6 said.

New file:

- locals: [several DWARF locals can share a name, so pair by declaration line](../symptoms/2026-11-22-1330-several-dwarf-locals-can-share-a-name-so-pair-a-local-with-the-die-at-its-declaration-line-before-taking-its-type.md)
  (rsw6's AddExplosion fix, with tyc's sweep that applied it everywhere).

Extended rather than duplicated:

- 11-21-1436 (sweep blind spots): a rename exposes a scope difference the name hid (RenderExtraPlayerShadows' pVeh,
  SeekEntityAiming's pTaskUseGun), and line-diff's operator lookup with rsw6's opfix;
- 11-20-1705 (a null test's spelling from the load column): a call's `!` is a column of its own, a register local's
  isn't, and a member test's one column with the DWARF scope gave AllocateMatrix `if (m_pMat) return;` (erf);
- 11-20-1528 (`if (x) return a; else {...}`): erf's compile-free scan and its four `else` landings, the inner `else`
  at depth 3, and erf2's `break; else` in WarpGangWithPlayer;
- 11-20-2155 (function-scope local = flat early return): erf's other direction, CreateAssociations' `continue` and
  AllocateMatrix, and erf2's finding that the rest of the 45 were LLVM's dropped empty blocks, mixed offsets or mobile;
- 11-21-0531 (below every key): cam2's four CCamera::Process changes at 0, the two that differ by cl's own numbering,
  and S/T above gHCM and BirdyCam's static at +2 (Camera -8..+4 to -9..+3); moving a local between blocks is net 0;
- 11-20-1052 (re-measure on main): how #3792 ended, cam2's merge with 7da0de65e breaking the same two functions, and
  blk's price for cheat.h's enumerators;
- 11-22-1156 (float getter brackets): not for int or enum getters (crL's no-node rule), so #2814's TaskAttack site
  isn't one; #1162's GetMatrix() untried.

crY's csweep rule (one release-order class means no count can change a function) was already its own 11-22-1155, so
nothing was added there.

**Learned:** most of these passes' rules were extensions of older files, not new ones. The `else` after an early
return was already nst's and cnr's (11-20-1528); erf's contribution is the sweep and the depth-3 inner `else`.
cam2's "below every key" was pay12's paragraph in 11-21-0531. blk's "re-merge before landing" was aud22's in 11-20-1052.

**Decided:** erf's two directions went into the two existing files for each direction, and its `!` rule into the
column file, rather than three new files that would repeat them. tyc and erf2 got a sentence each where they finish a
rule written here; their own write-up is left for the next docs pass.

**Next:** a docs pass for tyc #3809 (the fallback order of its pairing, the five ambiguous locals, ~240 platform-type
differences), erf2 #3811 (CalculateTrianglePlanes' declare-first form, GetCameraAvoidVehicle and
UseMobilePhone::MakeAbortable leads) and pay13 #3812.
