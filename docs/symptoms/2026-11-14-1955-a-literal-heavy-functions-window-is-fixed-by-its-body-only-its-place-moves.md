# A literal-heavy function's window is fixed by its own body: only where it sits in it moves

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.

Family: locals

**Symptom:** a count-fragile function with no pad flips when a header ahead of it gains declarations, and putting its
file in the DWARF's definition order doesn't widen its window.

**What it is:** the window is set by the function's own `refs=0` constant temporaries (`tools/logging-cl.py`'s
`constant` lines), mostly the string literals first seen in its body, against the fixed keys of its constants. Every
declaration ahead of the function moves all of them together, so the window's width (and which counts fail) comes
from the body alone; definition order, includes and header declarations only move where the function sits in it.
Measured (solo81), with `/FI` sweeps and with `N` declarations inserted at a line of the file (which moves only what's
numbered after that line):
- `CShopping::LoadStats` (49b6a0): its only `refs=0` temporaries are its three consecutive literals (`"r"`,
  `"data\\shopping.dat"`, `"prices"`), and it fails only at the 2 counts where the wrap from bucket 63 to 0 falls
  between them: 62 of 64 counts match, the widest this body allows.
- `GetControllerSettingTextKeyBoard` (52fe10): about 60 `refs=0` temporaries (its switch's literals, 2 apart because of
  the case labels between them, against the constants 1-12, 32, 35, 42, 50, 54, 94, 124, 178, 255, 1056). Inserting
  declarations right before it fails at the same counts as `/FI`, and inside its body up to its last `return` too, so
  it's the literals, not the parameters (the swapped `Action`/`ArrayToEnter` reloads are only where it shows). The
  widest run is the one it sits in, 19 counts (now 8 down, 10 up); the others are 12, 2 and 3, and from 13 to 27
  every other count matches. Android's definition order moves its literals by exactly 256, so nothing changes.
- `cHandlingDataMgr::LoadHandlingData` (5bd830): four `refs=0` literals, `"rb"` (first seen in ValidateVersion) and
  `"DATA"`, `"HANDLING.CFG"`, `""` (its own, consecutive). It matches when, of those, `"rb"` or `"HANDLING.CFG"` is let
  go first, and fails when `"DATA"` or `""` is. So its window depends on two distances: from `"rb"` to `"DATA"` (what
  the file defines between ValidateVersion and it) and from both to the constants' keys (everything ahead). Moving
  only `"DATA"`'s block matches from 17 fewer to 6 more; moving everything, from 41 fewer to 4 more.

**Try:** log a matching and a failing count and list the `refs=0` lines of the function only (as in
docs/decompiling.md#symbol-numbers): if they're all its own literals, the width is fixed and only the count ahead of it
can be chosen, by the original's declarations. Where one literal is first seen in an earlier function (`"rb"`), what
the file defines between the two is the second lever. For whether a set of header declarations fits, measure the
whole set at once: AnimBlendAssociation.h's 14 move 52fe10's and 5bd830's literals by 19 each.
