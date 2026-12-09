# 2026-11-13: the "is at both" sweep over every draft (ch17)

**Done.** `try-func.py SRC ADDR --symbol S --flags /DNONMATCHING` over all 259 `nonmatching` rows (game and
RenderWare), collecting every data-placement line above the byte count. 125 drafts print `is at both` (2290 lines), 16
print `in a section that's the other kind`. Nearly all of it is the draft being out of step with the original, so a
second pass asked the original instead: every absolute address its x87 instructions read, against the `__real@` literals
the draft's object refers to (same bytes, same operand size), read-only and writable apart.

| function | hint | what it was | before | after |
| --- | --- | --- | --- | --- |
| `CBrightLights::Render` (7241c0, specialfx.cpp) | `.rdata` literal 0.1f `goes to 8d5e48, ... the other kind` | `static float Size = 0.1f;` in the function (8d5e48 follows `C3dMarker::Render`'s static at 8d5e44) | 2 bytes | **matches**, with a named `Angle` (FAKEMATCH #2206) |
| `CBulletTraces::AddTrace` (723750, specialfx.cpp) | `is at both 858b50 and 859ef8` | two `> 0.0f` are `> 0.0` (a double zero, `fcomp qword ptr`) | 38 bytes | 36 bytes |
| `sub_5f1fa0` ComputeEntityBoundingBoxCornersUncached (PedGeometryAnalyser.cpp) | original reads 6.0f at 86c6a8, not the shared literal | a constant of the file after `ms_fClearTargetSearchDistance` (86c6a4); placeholder `unk_86c6a8`, Android has no name | 2487 bytes | 2487 bytes (the reference is now the original's) |
| `CAutomobile::PreRender` (6aab50, Automobile.cpp) | original reads 0.0002f at 871010 | `m_nSuspensionHydraulics * 0.0002f` is `DOZER_COL_ANGLEMULT`, which the file has | - | not edited (zsrv's draft): noted on #273 |
| `CHeli::ProcessControl` (6c7050, Heli.cpp) | original reads a writable 0.15f at 8d33a4 | the `GetRandomNumberInRange(0.0f, 1.0f) < 0.15f` compares with a `static float` | - | not edited (zyqvolt's #277): noted there |
| `CCustomCarEnvMapPipeline::CustomPipeRenderCB` (5d9900) | original reads 254.0f at 86be90 | already known (the file's comment on 0x86BE90) | - | nothing to do |

False hits, dropped: a double whose low half is a float's bytes (`CTrain::ProcessControl`'s 872508, 0.99975, for
-2.0f; 85a310 and 8725a0 for 0.0f); `.bss` zeroes; `CBike::ProcessControl`'s 8d323c and 8d3240, which are a struct
copy's `mov`s. Every other odd address the pass found (Camera.cpp's 862fxx and 8ccxxx, player.cpp's 865018,
Automobile.cpp's 870fd0, Bike.cpp's 8712xx, Planes.cpp's 871920...) is a named constant the draft already reads, the
same number of times as the original. No RenderWare draft has one.

**Learned.** Four symptom files (2026-11-13-1009-*): which `is at both` lines count; a writable float is a `static`;
`fcomp qword ptr` against zero is `0.0`; and why the right data fix made `CBrightLights::Render` worse (67 bytes) before
it matched: the six member pointers' C2 temporaries were one off mod 4, and one more temporary turns every pair back.

**Decided.** `unk_86c6a8` sits beside its draft, inside the `#ifdef NONMATCHING`, so the file's matched functions see no
new symbol; it moves up to the other three constants when the function matches. `Angle` is tagged, as the only
evidence for it is the temporary count.

**Next.** `CBulletTraces::AddTrace`'s 36 bytes are the three dot products' term order (ch8's note stands).
