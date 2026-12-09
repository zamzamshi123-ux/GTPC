# 2026-11-09: CPathFind::ComputeRoute matches (#25)

**Done:** `ComputeRoute` (452760, `sub_452760`) was a draft whose comment named loop padding, `nop`s after the `ret` and
a re-read of `iPathSize`. Taken out of its `#ifdef` as it stood, it compares byte for byte, so it's accepted. Its old
comment is gone.

**Learned:** compiling every draft with `NONMATCHING` defined and comparing each with `--equivalent` also turns up drafts
that already match: `try-func.py` refuses `--equivalent` for one with "it matches byte for byte", which is the cue to
`--accept` it.

**Left:** the rest of #25, as before.
