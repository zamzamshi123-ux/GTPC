# 2026-11-14: implt, implicit conversions' temporaries (#2366's finding) across the game code

## Done

- Six named-matrix blocks in matched functions, written so that the original's `lea` of the temporary came out, are
  Android's assignments again, as implicit conversions through matrix.h's `CMatrix(RwMatrix *, bool = false)`:
  CCutsceneObject::ProcessControl (5b1b90) and PreRender (5b1e00), CHandObject::ProcessControl (59ec40) and PreRender
  (59ecd0), CSpecialFX::AddWeaponStreak (7233f0, three) and IsOnScreen (6e67a0, `vecResult = camMatrix * In;`). All
  still match; no header changed.
- `CMatrix(camMatrix)` and `(CMatrix)camMatrix` push the constructor's eax like `CMatrix(camMatrix, false)` (added to
  the 2026-11-14-0158 symptom).

## Looked at, not changed

- Scan of the cl 13 game drafts (build/src-nonmatching objects against build/gta_sa_original.exe): every call to a
  constructor (or a function returning a class by value) classified by what follows it (`push eax`, `lea r, [esp+N];
  push r`, `mov ecx, eax`, `lea ecx`), the two sides' sequences aligned. After #2366 no draft differs in that form;
  the remaining differences (41da30, 430050, 604500, 606ba0, 45f380 and others) are scheduling, a constructor the
  original inlines (606ba0, 45f380's ScaleAll) or a missing call, not the temporary's form. Camera.cpp's 527fa0 skipped.
- FAKEMATCH tags in src/Game (165): none has a block, named temporary or slot local around a class temporary built by
  an out-of-line constructor; the slot-related ones (#2132, #2116, #544, #798, #1684) are about scalar locals, counts
  or inline CVectors.
- Helpers: /home/owner/.cache/gtasa-pc/helpers/implt/ (scan.py, fmtags.py); results in
  /home/owner/.cache/gtasa-pc/nearmiss/implicit-temps.txt.
