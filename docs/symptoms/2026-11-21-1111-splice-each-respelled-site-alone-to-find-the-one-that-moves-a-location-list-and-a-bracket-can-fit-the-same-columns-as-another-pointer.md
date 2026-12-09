# Splice each respelled site alone to find the one that moves a location list, and a bracket can fit the same columns as another pointer

Family: tools

**Symptom:** an r15c splice of a function gives every byte, but one inlined variable's location list isn't
libGTASA's, and the function had several pointer respellings at once (a PR that changed `pVeh->` to `pHeli->`
in four places, say), so the residue could come from any of them.

**Try:** splice each respelled site alone, and each with the others but without it. lds7 (#3686) on
`CCarCtrl::SteerAIHeliToKeepEntityInView` (42aeb0, carctrl.cpp), whose inlined `DotProduct`'s `v1` (at 11627) had
`r4+0x48` where libGTASA has none: with all four of #3650's respellings it differs, with only the fourth
(`pHeli->m_vecMoveSpeed.z` in `PredictedHeight`) it differs, and without the fourth it's libGTASA's. The other three
make no difference alone. All 824 of 824 bytes in every case.

Then check the columns. libGTASA's at 11595 (47, 49, 73, 75) fit two texts: our `pHeli->GetPosition().z +
pHeli->m_vecMoveSpeed.z * 100.0f`, which leaves the location residue, and
`pHeli->GetPosition().z + (pVeh->m_vecMoveSpeed.z * 100.0f)`, whose opening bracket makes up the one character `pVeh`
is shorter than `pHeli`, and which gives the columns and the full DWARF. The line is tab-indented in libGTASA. That form
landed (carctrl.cpp:8606), same bytes under cl 13 (try-func 0 failed):

```cpp
    float PredictedHeight = pHeli->GetPosition().z + (pVeh->m_vecMoveSpeed.z * 100.0f);
```

So when a respelling and a bracket both fit the columns, the DWARF decides. The same spelling in
`FlyAIHeliToTarget_FixedOrientation` (carctrl.cpp:1798) already has libGTASA's columns without a bracket (cam, #3691:
r15c 1160/1160), so it's not a pattern to carry over without a splice. Splices:
`~/.cache/gtasa-pc/fm/lds7/specs/heli*.py` and `heli*.out` (zsrv's machine).
