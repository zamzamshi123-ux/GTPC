# PC's `CPad::GetPad` is out of line, so libGTASA's inlined `GetPad(0)->accessor` costs the call

Family: calls

**Symptom:** libGTASA has an inlined CPad accessor record (`GetKeyJustDown`) whose row column is `CPad::GetPad`'s, so
the original wrote `CPad::GetPad(0)->GetKeyJustDown(i)`, and ours reads CPad's statics directly
(`CPad::NewKeyState.kAscii[i] && !CPad::OldKeyState.kAscii[i]`).

**Try:** keep the direct reads where PC's code has no GetPad call. On PC `CPad::GetPad` is an out-of-line function, so
cl keeps the call where clang inlined it, and GetKeyJustDown's `char` index adds a `movzx`. mac (#3599), whole-file
try-func, both listed as cl-needs-ours on #3403:

- `CCheat::DoCheats` (439af0): `if (CPad::GetPad(0)->GetKeyJustDown(i))` (inlined at 823, column 7) is 37 bytes off
  from +0.
- `CPad::EditCodesForControls` (541490): `GetPad(0)->GetKeyJustDown(C)` in the first loop (inlined at 4469) makes the
  function 0x5ee bytes against 0x5d0.

Mobile's GetKeyJustDown has a body of its own (RsKeyToOSWKey, LIB_KeyboardPressed), so the call may be mobile's.
Where PC's code does call GetPad, see the decompiling.md rows on a `call CPad::GetPad` whose result is unused; for
Pad.h's inlines, [11-17-0343](2026-11-17-0343-pad-h-inlines-libgtasa-has-flip-519810-in-every-form-tried.md).
