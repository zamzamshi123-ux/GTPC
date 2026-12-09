# cl folds a float constant expression passed to `cos` in double; a float local rounds it

Family: floats

**Symptom:** a local that only holds a constant expression isn't in libGTASA's DWARF (no location, no const_value: its
uses fold to constants there), and written in place the constant cl passes to a double function differs from the
original's in its low bits. `CTimeCycle::Initialise` (5bbac0): with `-3.0f * PI / 4.0f` written into the `cos` and
`sin` calls, the double at 86a6c8 differs.

**Try:** keep a float local where the low bits differ, and only there (dwt, #3505). cl folds `-3.0f * PI / 4.0f` in
double precision, while the original's value is the float-rounded one, which the local gives; `PI / 4.0f` is exact
either way, so the DWARF's form (no local) holds for it:

```cpp
    float fAzimuth = -3.0f * PI / 4.0f;
    m_vecDirnLightToSun.x = cos(fAzimuth) * cos(PI / 4.0f);
    m_vecDirnLightToSun.y = sin(fAzimuth) * cos(PI / 4.0f);
    m_vecDirnLightToSun.z = sin(PI / 4.0f);
```

`fElevation` went (same bytes); `fAzimuth` stays, tagged #3489 as a local the DWARF lacks. Other constants cl folds
unlike the original are decompiling.md's `RwMatrixQueryRotate` rows.
