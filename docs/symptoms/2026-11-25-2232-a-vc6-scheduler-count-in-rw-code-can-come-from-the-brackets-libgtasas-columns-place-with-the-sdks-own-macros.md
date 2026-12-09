# A VC6 scheduler count in RW code can come from the brackets libGTASA's columns place, with the SDK's own macros

Family: floats

**Symptom:** a VC6 RenderWare function matches only with invented copies of SDK macros (a named temporary per
product) or extra bracket pairs, because VC6's scheduler needs more `#611 paren` nodes ahead of a region cut than the
header's macros give, and a dot product's operands come out in the wrong order. Earlier passes swept single bracket
pairs on the readable sites and came up short (CameraSync 7ee5a0: 64 of the 69 parens needed ahead of the second cut,
sch's 128 forms, #2291).

**Try:** read the function's rows in libGTASA (`../gtasa-android/tools/lines.py <so> <mangled> --cols`) when it's
generic RW code, and count the columns. r4f (2026-11-25) did this for CameraBuildPerspViewMatrix and
CameraBuildParallelViewMatrix (inlined into libGTASA's CameraSync, bacamera.cpp 368-451 and 608-691):

- each RwV3dScale/RwV3dIncrementScaled call is one row at column 5, so the SDK's macro, and pos.z is `-` at 447:9 with
  the macro at 447:10, so `-RwV3dDotProduct(...)`;
- the scale line after RwV3dScale has `+` at 432:33, `*` at 432:45 and viewOffset's `y` at 432:67: with a 19-column
  constant ahead of the `+`, that's `((((scale * (camera->viewOffset.y)))))`, four `(` where earlier forms had one;
- the pos lines have `-` at 439:29, then `+` at 440:20 and the macro at 440:23: `0.5f - ((` then
  `(scale + (RwV3dDotProduct(...))))` on the next line;
- `-(camera->recipViewWindow.y) * 0.5f` (y at 429:39, `*` at 429:42) compiles under VC6 exactly as
  `(camera->recipViewWindow.y) * -0.5f`.

VC6 counts each nested pair round arithmetic (logged: `((((scale * (...)))))` has two paren nodes more than `(((scale) *
(...)))`, and a third pair round the pos line's sum one more), while a pair round a leaf or round the already bracketed
RwV3dDotProduct body adds none. Written that way in both halves, with the SDK's macros, CameraSync's big block gets 34
and 35 parens ahead of its two cuts, the original's, and whole-file try-func on bacamera.c is 0 failed. Where the
columns allow two spellings (`((((scale * (` or `(((scale) * (` at 432) only one matched. The kit is
`~/.cache/gtasa-pc/fm/r4f/kit/` (pv.py, pp.py: variant generators; lg6.sh with sch's cnt6.py for the region counts).

The pos.z products' operand order isn't the first commute pass's (which ranks `(paren [cameraLTM+off])` by the offset,
pos before at everywhere) but the late pass's, `2.X023` with X from the address temporary's number mod 4 (tv361 at.x,
tv368 at.y, tv375 at.z, then tv387/394/404 for pos y/x/z in the 4-bytes-off form). Shifting every one of the six by 1
or 3 (mod 4) gives the exe's x: pos first, y: at first, z: pos first. Here moving one pair per half from the first
scale line (`((camera->recipViewWindow.y) * -0.5f)`, which fits 429's columns too) to the pos line (`(((scale + ...`)
keeps both counts and shifts them: that is the matching form.

**Issues:** #2291 (closed by this change, then reopened): the two local macros and pos.z's hand-bracketed products
are gone.

**Correction (aud65, #4161, 2026-11-25):** the columns don't show the bracket counts above, only where characters sit.
One-pair forms padded with spaces (`0.5f + ( (scale) * (camera->viewOffset.y))`, `0.5f + (   scale * (...))`) fit
all 33 and 31 rows exactly as the nested ones do, and the pos sums' continuation lines leave their counts free. The
counts are VC6's scheduler payment, chosen by the bytes: #4161 put a `FAKEMATCH (#2291)` tag back on them (main's
bacamera.c:201 and 337), and #2291 is open again for them. The SDK macros and `-RwV3dDotProduct` stay backed. See
[11-26-0033](2026-11-26-0033-libgtasas-columns-pin-a-brackets-position-never-a-count-so-fit-a-one-pair-whitespace-padded-form-before-calling-a-count-backed.md).
