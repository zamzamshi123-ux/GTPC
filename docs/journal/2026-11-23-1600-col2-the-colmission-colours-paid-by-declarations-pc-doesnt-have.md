# 2026-11-23: col2, three COLMISSION colours from source, paid by declarations PC doesn't have (#2746)

**Asked:** asm/rdata's 859f2c, 866968 and 872680 (script4, Radar and Shadows' copies of COLMISSIONMARKER) from source,
as col did (journal 2026-11-23-0640-col), but paid by removing 4 symbols of rmd's reserve of declarations PC doesn't
have (journal 2026-11-23-1420-rmd, #3949), next to the move.

## Notes as I go

- Built on rmd's #3949 branch (ef8bdfc13, one commit on main 83e58e9fe) while it waits to merge: `matches`.
- The colours as col had them: specialfx.h's four `static const RwRGBA` (Android's specialfx.h:165-168, PC's tube alpha
  32) and the reads in script4.cpp (×2), Radar.cpp and Shadows.cpp; rows 859f20, 86695c and 872674 grow from 12 to 16.
- The payment, as close to specialfx.h as the reserve allows: specialfx.h's CBrightLight::Render, CShinyText::Render and
  CLightFx::Render (1 each), and CutsceneMgr.h's ProcessCutscene (1); CutsceneMgr.h is the nearest header ahead of
  specialfx.h (Renderer.h between them has nothing left in the reserve).
- Absence, each re-checked: no matched row, label, alias, data row or functions.csv entry in config/ (neither the
  `?Render@CBrightLight@@` nor the `CBrightLight__Render` form); no object in build/src or build/compiled defines or
  references the mangled names; specialfx.cpp and CutsceneMgr.cpp (and the overlay) have every function in
  config/matched. Android's specialfx.cpp and CutsceneMgr.cpp define none of them either.
- Before (rmd's branch): data-coverage.py: asm/ `.rdata` 0x727 in 15 files (`.data` 0x217 in 6, `.bss` 0xb8 in 3).
  link7.py --compare: `.rdata` 26.66% of the bytes equal, 0xa8e9 of 0x47f48 in place (14.67%); `.data` 98.79%,
  0x2e6d0 in place; objects laid out: `.rdata` 279 of 335, `.data` 216 of 217, `.bss` 239 of 241.
- First build with the colours and the 4 out: `matches` (23343eaae1b8ec10, the patched exe's sha256 equal).
  count-windows.py --shifts 0:0: all 19 fragile functions match (4e6f60, which reads the audio headers, matches in the build, as the payment sits
  ahead of weather.h). `.bss` order: the exe matches, so every unit's `.bss` (script4, Radar, Shadows, specialfx,
  CutsceneMgr checked with bss-order.py) is the original's. data-rows.py: nothing left to place.
- After: data-coverage.py: asm/ `.rdata` 0x71b in 12 files (0x3a3 in 11 without imports' 0x378; was 0x3af in 14).
  link7.py --compare: `.rdata` 26.81% of the bytes equal, 0xaa7b in place (14.81%; was 0xa8e9, 14.67%); `.data`
  unchanged (98.79%, 0x2e6d0); objects laid out unchanged (279/335, 216/217, 239/241).
- Gates on rmd's branch with the change: try-func --all 0 failed, `--nonmatching --link-only` built, check-relocation 0
  bytes differ with no pointer to explain them, link7.py --nonmatching --check exit 0, gen-ide.py --check exit 0,
  check-build-tools 0 problems. script9.cpp gets col's comment on why its pair stays (comment only).
- Rebased on main cf8b8c84a (#3949 merged, then #3951 and #3953) and every gate run again on that tree: build.py `matches`
  (23343eaae1b8ec10, the patched exe's sha256 equal), count-windows.py --shifts 0:0 19 of 19, try-func --all 0 failed,
  `--nonmatching --link-only` built, check-relocation 0 unexplained, link7.py --nonmatching --check exit 0, gen-ide.py
  --check exit 0, check-build-tools 0 problems.

## Learned

- rmd's reserve works as a payment for a change ahead of weather.h: a removal of a declaration PC never defined, in or
  just before the header that moves, pays a + there with no mobile-only declarations. 57 of the reserve's 61 are left
  (the four used here were specialfx.h's three per-entry Render()s and CutsceneMgr.h's ProcessCutscene).

## Next

- script9's pair (85a32c) still needs the precompiled header's copy order (symptom 2026-11-23-0640).
