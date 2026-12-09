# 2026-11-06: The NONMATCHING define, and checking pull requests

**Done:** `verify.yml` checks pull requests, and was tried on throwaway pull request #385: it passed on a clean commit, and
failed with a `failure` status on one that removed a function's asm. `--nonmatching` builds and `try-func.py --draft` now
compile with `/DNONMATCHING`, into `build/src-nonmatching`. Tried with a file holding an accepted function and a draft: the
exact executable, with the draft linked only into the non-matching build.

**Learned:** see the symptom on padding to 16 bytes. Two runs at once took turns on the build lock as intended.

**Decided:** drafts go in `#ifdef NONMATCHING` in `src/`, as there's no `wip/` folder to keep them apart. The matching build
never sees them, so a draft can't change or break it.

**Next:** the first real chunk.
