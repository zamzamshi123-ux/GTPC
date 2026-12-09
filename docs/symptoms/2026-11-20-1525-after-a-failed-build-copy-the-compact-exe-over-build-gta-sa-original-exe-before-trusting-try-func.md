# After a failed build, copy the compact exe over `build/gta_sa_original.exe` before trusting try-func

Family: tools

**Symptom:** `build.py` ends in `doesn't match` (`build/gta_sa_original.exe doesn't match config/gta_sa.sha256 ... 687
bytes differ`) because a dual or equivalent function linked from `src/` changed, and you want try-func's word on what
the change costs. try-func only warns (`the last build didn't match, so this compares against that, not the
original`) and compares against that file, which is the build's own output: it holds the compact exe's bytes only when
the build matches (the decompiling.md row on `build/doesnt-match`), and here it holds the changed function's new bytes.

**Try:** to measure a change against the original while the build fails, copy `deps/compact/gta_sa_compact.exe` over
`build/gta_sa_original.exe` and run try-func then. nol2 (#3592) did this to measure #3587 merged onto main 7e6d864f5:
`CCam::Process_DW_BirdyCam` (51b850) differed by 687 bytes against the compact exe, from #3587's Camera.cpp
declarations. Main's own Camera.cpp matched, so the
Camera.cpp hunks were taken out of #3587 (crJ measured them later, #3596). A later `build.py` that matches writes the
file again.

acc2 (#3994) met it while measuring two friends that cost Stats.cpp a symbol. The build differed at 55a780 and 51a740,
and a later try-func's "0 failed" compared against that failed build, so it meant nothing until the compact exe was
copied back (or a build matched again).

**`build.py --link-only --link7` is such a failed build** (cen7, 2026-11-28; tools/build.py on cd9f04a8d). Until
#4308's switch, LINK 7's link doesn't match: it's the "LINK 7 image, bytes that differ" measurement, 213,863 bytes on
cd9f04a8d. build.py still writes its image to `build/gta_sa_original.exe` (`REFERENCE`) and creates
`build/doesnt-match`. Then:

- `link7.py` refuses with `run tools/build.py first: this links its objects, and it has to match` (link7.py's
  `main`).
- try-func compares against LINK's image, as above.

So after measuring the image, run `build.py` again before any other tool, as doc68's and doc69's `meas.sh` do last.
cen7's `fm/cen7/kit/strict.sh` rebuilds and relinks first for the same reason
([the strict file](2026-11-28-0514-a-strict-text-check-compares-each-function-at-its-own-address-byte-for-byte-with-pointers-resolved-by-name-and-catches-identical-getters-of-a-shifted-block-counted-in-place.md)).
