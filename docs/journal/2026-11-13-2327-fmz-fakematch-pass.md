# 2026-11-13: fmz, a FAKEMATCH pass (nothing closed)

## Done

- **#2213 and #2214 (SphereCastVersusVsPoly 415cf0, CarWindscreenShatters 71c2b0).** One header form fixes both with
  Android's text: `DecompressNormalFloat` returning `(i / 4096.0f)` (71c2b0) plus `GetNormalOffset` returning
  `(m_compressedNormalOffset / 128.0f)` (415cf0). `try-func --all` then fails only `CCollision::ProcessColModels`
  (8 bytes, a C2 temporary count mod 4, see symptom 2026-11-13-2327). Not committed: about 60 knob combinations in
  ProcessColModels didn't bring it back. GetNormalOffset's bracket alone is harmless (all three still match).
- **#2189 (ProcessBoatControl 6dbce0).** Android's `GetModelIndex()` at both Skimmer tests and Android's `TurnOffset`
  local are back (they don't move the count). The four `(float)fabs` stay: the getters don't count here, and the
  other Android forms (MIN for the aquaplane limit, MIN/MAX for the rudder force and the z clamps, fSpeedSteerMod's
  else) change code of their own (2-2697 bytes); MIN for the aquaplane limit does move the count but turns its compare.
- **#2329 (ProcessDummyJet 501960, ProcessPlayerJet 501650).** No natural form found: `(float)x / 255.0f`,
  `float(x)`, `(Int32)`/`(Int16)` casts, `x * (1.0f / 255.0f)`, `x / (255.0f)`, and five spellings of the bool
  argument (`!= 0`, a Bool8 cast, a ternary, brackets, pPlane) are all 6/14 bytes. The sched log: the original issues
  `xor eax, eax` at cycle 13 and the fmul at 14, which needs the fmul ready a cycle later than the fild allows.
- **#2145 (CTaskSimpleUseGun::ProcessPed 62a380).** Android's form with the flag as bool, Bool8, Int32 or UInt8 is the
  same 2293 bytes; the layout difference is cl's, not the flag's type.

## Learned

- When two scheduler-node FAKEMATCHes read the same header inline, try brackets in the inline in the header's own
  style. Here it fixed both at once, and the one function it broke tells you what count to re-tune.

## Next

- ProcessColModels under the bracketed header: find one natural C2 temporary (or three fewer). Start from Android's
  `i` counter + unbracketed wheel test (1 byte, only the disk test's `jle`/`je`).
- Helpers: `/home/owner/.cache/gtasa-pc/helpers/fmz/` (varm.py takes (file, old, new) replacements in other files and
  per-target units; lcvar.py logging-compiles one variant; v/ holds this pass's variant files).
