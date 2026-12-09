# 2026-11-06: Two pull requests that broke main together

**Done:** `main` stopped linking once two files shared a string literal, and it's fixed. `report` caught it, as `verify` only sees
one pull request at a time.

**Learned:**

- What a compiled object doesn't place stopped being a COMDAT, so two objects with `"rb"` or `""` both defined it. Now it's a
  reference if the asm stands in for it, and the object's own if not, as a draft's constants are.
- The original really has some strings twice: `"rb"` is `mode` in the game and `aRb_0` in RenderWare. So an alias can't always be
  global, and a name with more than one label is applied per object.
- `cl` can leave sections after the string table, so `coff.py` adding names at the end of the file made them point at other
  text. They go at the end of the table now, moving what's after it.
- `try-func.py --all` compared what drafts refer to against what matching functions do, but a draft's references can't be read
  from bytes that don't match.

**Decided:** `check-relocation.py` isn't run by any pipeline. It fails on `main` now, on code between compiled RenderWare
functions, and whether that's the check or the code is unconfirmed.

**Next:** find out what `check-relocation.py` is seeing.
