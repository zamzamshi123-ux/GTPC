# A bracket cl needs, where libGTASA's row has one column for the whole bracket, is a macro's own parentheses

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.

Family: floats

**Symptom:** a product only matches with brackets that change nothing in C++, `(pLink->DirXb * 0.01f) * Invert`, and
`tools/line-diff.py` gives a `col` hunk with fewer columns on the original's side than on ours *and* on Android's
(unbracketed) text: carctrl.cpp's link directions, ours `[16 71 77 86 88 108]` against libGTASA's `[12 86 88 108]` in
`CCarCtrl::SteerAICarWithPhysicsFollowPath` (434900). The FindLinkPointer, the `ldrsb` of DirXb, its `vcvt` and the
multiply by 0.01f are all at column 12 in `lines.py --cols`, where a written-out expression has the member and the
operator at their own columns; only the outer `*` (86) and the Invert member (88, 108) have theirs.

**Try:** a macro with the bracket in its body, `#define UNK_MACRO_422760(d) ((d) * 0.01f)` (placeholder name), at every
such line: the hunks become same-count spacing hunks in the six carctrl.cpp functions line-diff can compare there
(422760, 427740, 428040, 434900, 42de80, 436540; 426ef0 doesn't compile in Android's file and 435830's mobile copy has
no rows for these lines), and the five matched
ones (422760, 427740, 428040, 434900, 435830) still match. Without the body's parentheses, four of the five fail. The
columns also gave the operand order: `ClipTargetOrientationToLink` (422760) has the macro first and `* InvertDirLink`
after it (`[16 42 44]`), where ours had `InvertDirLink * (...)`, and the rows' order matches too. The distance from
the macro's column to the outer `*` gives the name's length (11 characters with the member as the argument).
