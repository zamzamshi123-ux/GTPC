# 2026-11-15: two FAKEMATCH tags go, as cl 13 writes `(int)(x * c) + k` as `k - ftol(x * -c)` (fmE2)

**Done:** continued #2576's pass over the C/D rows of the FAKEMATCH triage that it didn't reach, against the newer models
(libGTASA's code-less lines #2576, `fst` and the reload #2574, rotated loops #2575, `$T` numbering #2565, block order
#2564, dead stores #2561). Skipped, as before: issues with others' claims or replies in the last 6 hours, count-only and
padding tags, #454, 606ba0, Camera.cpp, and the units the fixup agent holds.

- **#878** `CPlantMgr::UpdateAmbientColor` (5db310): Android's current text, `uint16 c = (uint16)(x * 255.0f) + 64;`
  for each colour, matches. cl 13 compiles it to the original's `fmul [-255.0]; ftol; mov ecx, 40h; sub ecx, eax`, which
  the tag spelled out as `64 - (uint16)(x * -255.0f)`. The rows had never been retried since the issue was filed.
- **#1163** `CVehicle::AddWaterSplashParticles` (6ddf60): the same compiler form. The original's `1 - ftol(Rain * -2)`
  trip count comes from `int32 splashCount = 1 + int32(CWeather::Rain * 2.0f);` with `j < splashCount`. Android's
  `j <= splashCount`, `j < splashCount + 1` and the counted-down forms keep `fadd st, st` and the `lea +1` (6 off). Of
  the forms that match, libGTASA's row 6619 (conversion 30 characters in, the multiply at 45, two columns) fits only
  `1 + int32(` exactly. A C-style cast adds a paren column, an increment on its own line has no line to sit on (6619
  and the loop's 6620 are consecutive), and counting down from `splashCount + 1` puts the loop's test 14 columns late.
- `CEscalator::AddThisOne` (fluff.cpp, untagged): `1 - (Int32)(LengthB / -3.2f)` back to Android's
  `(Int32)(LengthB / 3.2f) + 1`.
- **#614** `CCarFXRenderer::InitialiseDirtTexture` (5d5bc0): under #2561 the preheader's dead pointer store can't come
  from a reader in a dead block. `if (false)`, a false bool flag and `if (drDepth > 4)` each give Android's code (61
  instructions). Only a store of the alpha's own value gives the original: the self-assignment, `if (drDepth == 4) p = p`,
  and fmd's `* 1`/`| 0`/`+ 0`/cast forms. The tag's statement is the plainest spelling of that, so I asked the maintainer
  to close the issue. No code change.
- Checked with variants, tags stay: #492 (the `<=` sense and the arm order both decide it: `if (<= 0) return -1; else
  { loop }` is 9 off, Android's current `> 0` with no else 9), #983 (Android's door after the if 60 off, before it 36;
  libGTASA's 10 code-less lines per case fit a braced if/else better than Android's form), #2303 (#2460's lead: the side
  loop at Ped.cpp:1214 as a while or a for with no increment is 523 off).
- Read only, no new model applies: #1082, #1208, #2035, #2165, #2182, #2197 (#2574 doesn't apply: the size's first use
  reloads it from memory, and the copy kept on the x87 stack is a CSE of the repeated expression), #2237, #2356, #2403.
  Notes are in the triage file.

**Learned:** cl 13 negates a float constant and turns the add into a subtraction from `k` when an integer conversion of a
product is added to a constant (symptom 2026-11-15-0459). So a negated constant next to an `ftol` isn't evidence of a
negation in the source. Camera.cpp:12910 (at 557c77612)'s `25 - (int32)(blur_delta * -255.0f)` has the same shape, but I left it
because Camera.cpp was out of scope.

**Next:** the rows this pass didn't reach (listed in the triage file's fmE2 header line), and the Camera.cpp site.
`helpers/fmE2/bt.py` is gp3b's batch runner with objects taken through `try-func --keep`, since #2569 (tl2) moved
try-func's objects out of `build/src/`.
