# 2026-11-15: a bracket in place of #2206's Angle local, and Camera.cpp's blur alpha in Android's text (fmE3)

**Done:** the third pass over the C/D rows of the FAKEMATCH triage, on the rows #2585 didn't reach and the RenderWare
rows, against the late-temp origin hook (#2579), libGTASA's rows (line-diff), the ftol negation (#2585) and the VC6
models (#2555, #2558). Skipped: #2344 (tvapply's claim), count-only and pad tags, and the agents' held functions.

- **Camera.cpp:12910 (at 58fbe2520)** (`CCamera::Process`, 52b730): Android's `(int32)(blur_delta * 255.0f) + 25` in
  place of   `25 - (int32)(blur_delta * -255.0f)`, #2585's form. Every matched function in Camera.cpp still matches.
- **#2206** `CBrightLights::Render` (7241c0): the tvorigin log shows the big light's Up/Side member pointers are late
  temporaries made by the loop optimiser after the whole function's value numbering, ranked by number mod 4, and the
  Angle local moved them by one. Of 42 single brackets on Android's text most moved them as well but flipped the small
  light's X/Z pair; only a bracket round X's or Z's product matched, and line-diff refutes Z's (a `shift`) and leaves
  no   hunk for X's, where the Angle local has two. `float X = (CMaths::Sin(Vertex * (PI / 4.0f)) * Size);` replaces
  the local   (symptom 2026-11-15-0730).
- **#2038** `CCheckpoints::Update` (7229c0): narrowed. pointDir.z's pointer is an unroller IV temporary, x/y/multiSize
  strength-reduction groups made later; with a = new nodes in the value numbering and b = new nodes in the loop copy's
  re-numbering, the original's three orders need (a, b) = (2, 2) or (3, 1) mod 4 (the tag's locals give (6, 2)). No
  single bracket of 62 and no pair of the distance lines' 10 changes it. libGTASA's rows for the two distance tests
  (4158, 4182) aren't Android's text either (a shorter compare), but don't name one.
- **#2302** `ProcessAIHeli` (4fee20): libGTASA's columns refute the six pairs (one pair round `xy + 1.0f`) and the
  untagged bracket round DistantVolume's first log term. Android's text fits the rows on seven lines where ours
  doesn't   but is 17 instructions off (8 with our DistantVolume bracket kept); no single bracket on it helps.
- **#1164** `TakePhotograph` (73c1f0): the y/z terms of Android's Magnitude are the split temporary's members ($406 y,
  $404 z), below the function's first late temporary (tv544), so #2579 doesn't cover them; rank = number × 32, y
  first.   The open question is why the split numbers z before y.
- **#1162** `SpecialEntityCalcCollisionSteps` (6d0e90): the x products rank by the inliner's per-site `$T` numbers mod 8
  (early symbols, not late temporaries); every GetMatrix() adds one `$T` per site. line-diff shows Android's
  GetMatrix()   at the first site fits libGTASA's columns (ours with m_pMat doesn't), but fmD's 64 combinations
  exclude it.
- **#529** `SkinAtomicConstructor` (7c6a80): Android's store, the macro's result, a pointer-to-pointer store, two stores
  and an inlined helper taking `RPSKINATOMICGETDATA(atomic)` (#2558's expression argument, static, `__inline` or both)
  all fold the add into `mov [ecx + eax], 0` (2 off); only the memset keeps `add ecx, eax`.
- Bracket batches with no result: #2012 (4 off), #2151 (Android's text 116, a bracket round the else-if's product 94),
  #2116 (8),   #1164, #1162. The batch helper (`helpers/fmE3/run.py`, `brk.py`, `spec_*.py`) runs Android's text plus
  every single   bracket in one try-func run per 60 variants.
- Read only, no new model applies (naming, witnesses, the inliner, EH, colouring, frame slots): #795 #798 #811 #1038
  #1233 #1525 #1622 #1691 #2155 #2193 #2194 #2244 #2252 #2329 #2335 #2390, and the RW rows #457 #993 #1973 #2167 #2265
  #2275 #2291 #2325. Notes are in the triage file.
