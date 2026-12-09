# libGTASA spells 63 headers in another case, and line-diff's two exact name compares miss them

Family: tools

**Symptom:** a header inline's line-diff (`tools/line-diff.py`, or a kit built on it) says every line of libGTASA's
copy is "no original line", in ours and in Android's text alike, so the function looks compared and Android-shared
when nothing was compared; or a `.cpp` function's `hdr` hunks show a header twice, as two unrelated files (ours
`Pool.h` against orig `-`, ours `-` against orig `pool.h`).

**Try:** compare file names case-insensitively. libGTASA's line table and DIE file names spell 63 headers in another
case than Android's files (cic, 2026-11-20, `fm/cic/case-table.txt`): `Matrix.h` (443 functions with rows under it,
Android's and ours `matrix.h`), `pool.h` (234), `general.h` (137), `vector.h` (134), `streaming.h` (118), `rect.h`
(71), `events.h` (65), ... Every `.cpp` unit is spelled exactly as Android's file, no name carries a directory, and no
unit spells one header two ways. line-diff matches names exactly in two places:

```python
# joined(): a header inline whose rows are under events.h never matches mainfile Events.h
        out.append((ins, (None if f == mainfile else f, line, col, st)))
# diff(): per-header `hdr` comparison, keyed by the exact name
        for f in sorted(set(ha) | set(hb)):
```

1. In `joined()`, 37 libGTASA functions have their own rows under `events.h` or `taskpolice.h`; 29 of them are header
   inlines the header-inline sweep compared (26 in Events.h, 3 in TaskPolice.h), and none was really compared. hdl
   (#3610) lower-cased the compare in its `hdr.py` copy and re-ran them: all pair, every hunk Android-shared.
2. In `diff()`, 1,096 of lhd's 9,182 `.cpp` functions had a header split this way (1,276 header comparisons that never
   happened). cic re-ran them through a wrapper that lower-cases the names (`fm/cic/kit/ci.py`): `hdr` hunks 3,499 to
   1,025, 12 spurious ours-alone hunks gone, no new ours-alone hunk; a control run of 40 functions unpatched had the
   same non-`hdr` hunks.

The DWARF sweeps (inlined calls, arguments, locals) pair by callee and variable name, and the dump passes take the
main file from the DIE's own unit, so they weren't affected. The fix in line-diff itself (not made, tools/ is the
maintainer's) is `.lower()` on both sides of each compare, e.g.
`(None if f.lower() == mainfile.lower() else f.lower(), line, col, st)`.
