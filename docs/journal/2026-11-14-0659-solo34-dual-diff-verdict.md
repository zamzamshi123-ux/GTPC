# 2026-11-14: solo34, `dual.py --diff`'s false `not dual`

**Done**
- Found why `tools/dual.py --diff` said `VC10 DIFFERS` / `not dual` on 403d60 with identical listings, where the plain run
  and `try-func.py --dual` say `dual` (solo32's report, 2026-11-14-0645). `Comparison.compare_section` wrote the
  side-by-side listing into `self.problems`, and with `--diff` (`full`) it lists every function, differing or not. So any
  function compared with `--diff` had problems, and so a `DIFFERS` verdict, whatever its bytes. No relocation, padding,
  stale build or length difference was involved.
- Fix: the listing of code that doesn't differ goes to a separate `listing`, which `one()` prints before the problems;
  `compare()` takes an optional `listing` list for it. Code that does differ is listed among the problems as before, and
  the plain run, `--mapped` and `try-func.py`'s `Checker` don't pass `full`, so nothing changes for them.
- Checked: plain and `--diff` on all 184 `dual` rows both print `dual`, and on the six `equivalent` rows with a
  `certain` Steam pair (4104e0, 45cea0, 45d4b0, 45d6c0, 45dde0, 4600f0) both print `not dual`. `try-func.py --all`
  (which checks the dual rows through `Checker`) ends in `0 failed`. Running eight `dual.py`s at once on rows of one
  source broke two runs (40e560: VC10's object read empty; 4058d0: stopped after the cl 13 line), which looks like a race on
  the shared object path; both give `dual` either way run alone.

**Learned:** a `--diff` verdict was never worth anything before this; the `dual`s recorded so far came from the plain run or
`try-func.py --dual`, which were right.

**Next:** 4104e0 `CColStore::SetCollisionRequired`, still `equivalent`.
