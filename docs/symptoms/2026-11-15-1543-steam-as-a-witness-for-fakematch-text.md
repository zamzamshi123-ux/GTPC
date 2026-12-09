# The Steam re-release as a witness for a FAKEMATCH's text

Folded into docs/decompiling.md#dual-matches on 2026-11-15.

Family: tools

**Symptom:** a function matches under cl 13 only with a form tagged FAKEMATCH because no source backs it (Android's
text differs, libGTASA's rows are the mobile revision's, or the text is invented), and the function isn't one
`config/steam.csv` maps, so `dual.py` says nothing about it.

**Try:** compile the tagged form and each natural alternative with VC10 and compare with the Steam exe's copy. A
function's VC10 bytes can be searched for in the Steam exe with the relocations masked (an exact, unique hit is a
`certain` pair by docs/steam.md's rule); with a temporary `config/steam.csv` row, `dual.py --diff` gives both
compilers' verdicts in one run. Results of 2026-11-15 (steamfm): Android's text gives Steam's bytes and the tagged
form doesn't for `CPhysical::ApplySpringCollision`/`Alt` (543c90/543d60, Steam 554ba0/554c70: VC10 keeps Android's
`m_fMass * 0.008f * 2.0f * fSpringStrength` tree, `fmul qword 0.008; fadd st, st`) and
`CPed::SpecialEntityCalcCollisionSteps` (5e3e90, 5ffbd0). Only the tagged form gives Steam's bytes for
`IsEnvirinmentMappingSupprted` (5d8980, 5f4530: VC10 keeps the `movzx` only with the dead second def), the
`IsWeaponFlagSet(WEAPONINFO_AIMWITHARM)` sites (609f80, 609710, 67e7b0: Steam has the bool's `shr; test al, 1`,
Android's `m_nFlags &` gives `test byte ptr [eax+18h], 2`), the Radar corners (584a80, 584d90) and
ProcessCurrentString's store placement (71a220: the pre-#2632 placement is 87 masked instructions off Steam, the current
one 14). Steam can't tell when VC10 compiles both forms alike (563950, 4e6550's `||`), when VC10's code is far from
Steam's anyway (70fae0's frame), or for RenderWare (the Steam exe links the same RW objects: 81e720, 7ffff0 and
7c78a0 are 1.0's bytes there).
