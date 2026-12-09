# 2026-11-30: one shared CLAMP for the clamp-shaped MAX/MIN nests (#4635)

**Done.** Maths.h has a CLAMP(x, lo, hi) next to MIN and MAX, `MAX(lo, MIN(hi, x))`: Android's name and argument
order (its Camera.cpp and Transmission.cpp each define one), with the body of PC's commonest clamp spelling. 68 of the
164 clamp-shaped nests in src/Game now use it. Each was tried on its own, in file order, with try-func on its file, and
kept only if the file still had `0 failed`. Camera.cpp's file-local CLAMP (Android's, `x < lo` first) is gone. Its
eight uses change the bytes under the shared one, so they're written out in place, as the one-home-per-macro rule
wants.

**Learned.**
- cl 13 keeps the source's compare order, so each spelling of a clamp gives its own code. All 68 sites that convert
  were spelled exactly `MAX(lo, MIN(hi, x))`, the macro's own tokens. No site spelled any other way kept its bytes, and
  that includes `MAX(lo, MIN(x, hi))`, the same nest with the inner operands swapped.
- One site that doesn't fit can change every function after it in its file (AEVehicleAudioEntity: 65 functions
  differ when all its sites are converted at once), so the sites have to be tried one at a time.
- A sweep that checks try-func's last line must match `0 failed` as a whole line: a test for "ends with 0 failed"
  passes `20 failed` as well. That let three AEVehicleAudioEntity sites through at first, and the link caught them
  (the location counter moved backwards at 4f7f20).
- The CMaths::Min/Max nests never fit a macro: the inline evaluates its argument once, and the macro evaluates it
  twice or three times.

**Left as they are** (the bytes change under CLAMP): 18 `MAX(lo, MIN(x, hi))`, 22 `MIN(hi, MAX(lo, x))`, 8
`MIN(MAX(x, lo), hi)`, 4 `MIN(hi, MAX(x, lo))` (Sprite.cpp), 12 `MAX(MIN(x, hi), lo)` (PostEffects.cpp), 28 CMaths
nests, and Camera.cpp's four `MIN(hi, MAX(lo, x))` / CMaths ones. These are not clamps, so they weren't tried: the gear
chains in AEVehicleAudioEntity (2388, 2511, 2759), carctrl 2494, weather 506 and WaterCreatures 158.

**Next.** A second shared macro for the next commonest spelling, `MIN(hi, MAX(lo, x))` (22 sites), would need a
second name for the same clamp. Not done without a ruling.
