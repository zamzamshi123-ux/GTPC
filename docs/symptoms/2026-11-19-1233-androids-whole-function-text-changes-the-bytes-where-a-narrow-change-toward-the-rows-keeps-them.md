# Android's whole-function text changes the bytes where a narrow change toward libGTASA's rows keeps them

Family: order

**Symptom:** `tools/line-diff.py` puts hunks on an untagged matched function, Android's text has none there, and
compiling Android's whole definition in its place moves many bytes, so the rows look unreachable. From ld2's sweep
(#3409, Android's form against ours): `BreakObject_c::Init` (59e750) 502 bytes from +3, `CPed::DoesLOSBulletHitPed`
(5f01a0) 93 bytes from +55, `CAutomobile::PreRender` (6aab50) 4828 bytes from +812, the `return new` CreateSubTask
switches 226-949 bytes.

**Try:** change one thing at a time toward the rows: a local, a name, a cast, an `if`/`return` shape. Over ld1, ld2,
ld3, c403, c409 and c4c (#3404, #3408, #3411, #3413, #3416, #3417, #3425) such changes kept cl 13's bytes in dozens of
functions, where whole Android definitions rarely did (`CInformGroupEvent::Process`, 4b29e0, was one). A local for a
pointer, or a call split into a local and a use, kept them every time:

```cpp
CGarage *pGarage = &aGarages[NumGarage];      // CGarages::IsGarageClosed (447d30), #3404
if (pGarage->GetState() == CGarage::GSTATE_CLOSED)
```

So did a `(float)` on an int denominator that was converted anyway (the seven `Process_DW_*` cameras' `t`, #3404):

```cpp
float t = (float)(curTime - gDWCineyCamStartTime) / (float)(gDWCineyCamEndTime - gDWCineyCamStartTime);
```

and `float(a + b) / Total` in `CCarCtrl::ChooseModel` (424ce0). For the three functions above, the narrow change was
the null and type tests split to depth 1 (59e750), the `PED_FALL` test made an `if` round the other tests (5f01a0) and
an `else` alone on its line (6aab50): each matched with the rows' form. ld1's 15 contradictions (#3403) went the same
way: 14 got a row-fitting form with cl's bytes in #3416 (2 partly).
