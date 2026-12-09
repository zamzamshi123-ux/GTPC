# 2026-11-18: CReplay::ProcessLookAroundCam's FAKEMATCHes (#2748), notes only

**Done:** looked again for natural forms of the two invented parts of `CReplay::ProcessLookAroundCam` (45d760): asm8's
dead read of `CamPos.y` and `.z`, and Forward, Up and Right declared at the top of the block with `Dir *= 0.25f`. About 20
variants, counted with `rank-drafts.py --status matching 45d760` on the edited file. None matched; the function's comment
lists them with their counts. The tags stay.

**Learned:**
- The logging compiler's `commute` lines for the `+=` show what the dead read does. It makes the IL refer to `CamPos.y`
  and `.z` before the `+=`, so they take the locals pool's freed numbers `$24` and `$26`, under the target temporary's
  `$556` and `$558`, and the target's members rank first, as in the original. Without it they're `$559` and `$561`.
  `CamPos.x` is `$491` against the target's `$489` both ways, which is already the original's order. So the original
  referred to y and z but not x before the `+=`, or split them earlier. No statement that does that and emits no code
  has been found.
- `tools/logging-cl.py` fails on Windows the first time with a `PermissionError` when it deletes the `C2.DLL` it just
  copied: the copy is read-only, and `os.remove` won't remove a read-only file there. A wrapper that clears the
  read-only flag first, before `os.remove` and `shutil.rmtree`, works around it.

**Next:** find a code-free reference to `CamPos.y` and `.z`, or a reason they'd be split before the target. The
place to look is the pass that splits a local into its members, and when it numbers them. Fix `logging-cl.py`'s
read-only copy on Windows.
