# A run of `mov eax, ecx; ret` copies can be the implicit constructors of arrays the file defines

Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-15.

Family: classes

**Symptom:** unreferenced `mov eax, ecx; ret` stubs sit among a file's inline copies (script.cpp's 463730, 463740,
463790 and 4652a0; clouds.cpp's 712f80 and 712f90), and nothing in Android's headers declares a constructor for them.

**Try:** define the file's global arrays and objects of those structs where Android's .cpp defines them
(`UpsideDownCars`, `StuckCars`, `ScriptSphereArray`, `ScriptSearchLightArray` in script.cpp; `CClouds::ms_vc` and
`ms_mf` in clouds.cpp). cl then emits the implicit constructors `??0stuck_car_data@@QAE@XZ`,
`??0script_sphere_struct@@QAE@XZ`, `??0script_searchlight_struct@@QAE@XZ`, `??0CStuckCarCheck@@QAE@XZ`,
`??0volumeClouds@CClouds@@QAE@XZ` and `??0movingFog@CClouds@@QAE@XZ` in the binary's order, and the initialisers fold
away, as the original has none. A `mov eax, ecx; ret` followed by a `ret` right after a file's copies is often the
empty constructor and destructor Android defines at the top of the .cpp (`CCustomCarEnvMapPipeline` 5d80b0/5d80c0,
`CGrassRenderer` 5dab80/5dab90, `CAEBankLoader` 4dfb10/4dfb20 with PC's extra members). The header's two
declarations count: CGrassRenderer's pair stays in asm for now, as it moves Init_overlay.cpp's LoadHandlingData out of
its window (#2498).
