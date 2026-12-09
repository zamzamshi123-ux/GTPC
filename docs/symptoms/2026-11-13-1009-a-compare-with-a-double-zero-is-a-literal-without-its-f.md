# `fcomp qword ptr` against a zero is a `0.0` without its f

Folded into docs/decompiling.md#floats on 2026-11-14.

Family: floats

**Symptom:** the original compares a float with `fcomp qword ptr [859ef8]` (the double zero) where the draft has `fcomp
dword ptr [858b50]` (the float one): one byte each (`dc 1d` for `d8 1d`), and `try-func.py` says `data at 0 of .rdata is
at both 858b50 and 859ef8`. `CBulletTraces::AddTrace` (723750), the two `Point1InCamSpace.z > 0.0f` ahead of the audio
events.

**Try:** write that comparison with a double literal, `Point1InCamSpace.z > 0.0`: cl keeps the qword compare for it,
and the function's other tests against `0.0f` keep the float. 38 bytes to 36 there (what's left is the dot products'
term order).
