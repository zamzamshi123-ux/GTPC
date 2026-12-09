# 2026-11-15: fold1, links to folded symptom files repaired

**Done:** the link pass that the folding left for its own PR. 169 markdown links in docs/ (78 files: decompiling.md's
table rows, journals, symptom files) went nowhere. Each now goes where its content is:

- a link to a symptom file that still exists, written relative to the wrong folder (a row copied from a symptom file
  into decompiling.md keeps its `2026-...md` link, which there resolves to docs/): the file's right relative path;
- a link to a file `foldsymptoms.py` folded and deleted: the decompiling.md table its row is in, from the README's
  list (`#calls-and-inlining-calls`, or `../decompiling.md#...` from journals and symptom files);
- a link to one of the nine files fold1 dropped as duplicates or superseded: the table of the file that kept its
  content;
- `../decompiling.md` and `../steam.md` inside decompiling.md: `decompiling.md` and `steam.md`.

Only link targets changed; no text. The script is fold1's scratch `fixlinks.py`; run with `--write` it repaired them all
and a second run finds none.

**Learned:** the rows the tool appends carry their files' relative links unchanged, so every row that links a sibling
file is broken in decompiling.md from the moment it's folded. `foldsymptoms.py` could rewrite `](2026-...md)` to
`](symptoms/2026-...md)`, or to the target's section once that's folded too, as it appends a row; that's a tools change,
out of a docs pass.

**Next:** the three symptom files added since fold1 started (2026-11-15-2241, 2254, 2259), and whatever comes after,
in the usual way.
