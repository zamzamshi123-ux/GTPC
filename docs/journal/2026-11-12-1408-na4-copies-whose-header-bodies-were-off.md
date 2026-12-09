# 2026-11-12: Copies whose header bodies were off (na4)

**Done:** five unreferenced copies placed, each in the run of the file that emits it:

- Building.cpp, the head of the first game object's run after the MD5 object: `vector constructor iterator` (`??_H`,
  403d60, equivalent: the crack's padding at 403d7b-403d80 is three nops where cl has `lea ebx, [ebx]`) and
  `CBaseModelInfo::GetNumRefs` (403d90). The header returned `int16` and gave `mov ax`; Android's `int32` gives the
  original's `movsx eax`. The full build and `--all` are unchanged by the return type.
- PC_GrassRenderer.cpp: `PPTriPlant`'s constructor (5dac60), `CPPTriPlantBuffer`'s destructor (5dac70) and constructor
  (5db090). The constructor had been cut down to the table loop to suit the static initialiser at 8508c0; with Android's
  two zero stores put back both match (symptom 2026-11-12-1408).

**Learned:** the untried-copies sweeps only see a copy whose header body is already right. A copy the file emits under
the right name, but with other bytes, is worth reading against Android's body.

**Next:** the remaining unplaced copies in na4's units (Shadows.cpp's run at 706c20-706c50, hud.cpp's 588800/588830, the
`ret` nullsubs) have no emitter in our sources yet.
