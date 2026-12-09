# Alias rows that must stay though their unit doesn't use them: contested names, a library's string, and constants into another unit's data

Family: tools

**Symptom:** a sweep for stale alias rows
([11-21-1958](2026-11-21-1958-an-alias-row-is-used-only-when-a-relocation-in-a-kept-section-names-it-and-each-data-placement-leaves-its-units-local-rows-stale.md))
finds rows whose own unit's object never names them, or rows that point into another unit's placed data, which the
owner's definition already covers.

**Try:** keep these kinds (als, #3733); removing them changes the link even where the unit doesn't use them:

- **A contested row whose removal would leave its name uncontested.** A name with two or more labels is per unit:
  `ready_object` sends each unit's reference to its own row's label (tools/build.py:920-925), and the script writes no
  global line for it. Remove a row and the name gets a global `"name" = label;` line, which also redirects library
  objects' references. Five stay for that: `??2@YAPAXI@Z` (VehicleModelInfo, `_Znaj`), `??ZCVector` (TaskSecondary,
  `CVector__Sub`), and RW plcore's `rb`/`wb` strings (bafsys, bastream). A contested row can go when the name stays
  contested without it (`?AffectsPed@CEventVehicleDamage@@...` in TaskFlee and Vehicle went).
- **A row only another object uses.** Of the two `(null)` string rows, `RenderWare/driver/d3d9/d3d9dxttex.csv`'s
  `??_C@_06OJHGLDPL@?$CInull?$CJ?$AA@,aNull_1` stays, because LIBCMT's `output.obj` takes `(null)` through it. cpuext's
  `GenuineIntel`/`AuthenticAMD` are the same.
- **A constant row into another unit's data (5350 of them).** Without any alias, `ready_object` localises a used
  `__real@`/`??_C@` (build.py:109, 916-919) and its copy lands in the discarded `.unused`.
- **A data or vtable row into the owner's data (4227 and 47).** These are redundant at link time, as the owner
  defines the name. But try-func's `record()` (tools/try-func.py:865) adds a row for every data reference it accepts
  outside a MATCHING function, so the next `--accept` in that unit brings them back. Dropping them needs a tools/
  change first (#2746's "drop the data aliases" step).

Rows into another unit's data that the owner doesn't define (25) carry the reference and stay, but several are a
name or type mismatch worth a look: clouds' `?specularLight@@3U_D3DLIGHT9@@A` points into
CustomCarEnvMapPipeline's `?specularLight@@3PAEA`, Floater's `pWakeFx`/`pWatersplashFx` into fx.cpp's section, five
`PC_Scratch` rows into osw.cpp's, and `?miGrassplant@@3GA` at ModelIndices' `MI_GRASSPLANT`
(`~/.cache/gtasa-pc/fm/als-result.txt` has all 25).
