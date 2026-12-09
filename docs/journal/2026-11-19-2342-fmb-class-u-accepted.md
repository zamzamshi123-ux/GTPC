# 2026-11-19: fmb, the maintainer's ruling on class U: 14 issues' tags become notes

**Done:** comments and CONTRIBUTING.md only, so neither exe's bytes change. The maintainer accepted class U of fmb's
triage on #3296 (2026-11-20) as the original's source. The class covers plain forms that libGTASA can't tell from
Android's, either because the r15c splice is identical or because the rows have the row-less room the form needs,
where cl rejects every other plain form tried. This is #2129's footing, and the ruling also settles aud18's re-tag of
#3027. Each tag becomes a note that names the class and keeps its measurements.

The 23 tags of #798, #1751, #2113, #2182, #2237, #2403, #2429, #2658, #2830, #2832, #2862, #3005, #3027 and #3284 are
now notes.

CONTRIBUTING.md gets one policy line next to the others, listing the classes the maintainer accepted (U, T, K, ST,
M9, O's plain parts, B's PC-only brackets) with P1 and S1, so later agents don't tag them again. The debt classes
(L, D, V, I, W, N, R, H) stay tagged.

**Next:** T, K and M9, ST, and O's plain parts with B's PC-only half, each in its own PR.
