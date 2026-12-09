# A file-scope global the exe puts after a header constant, or among function statics in function order, was a function static

Family: data

**Symptom:** a global of ours that only one function uses sits where no file-scope definition can put it. Either the
exe has it in `.bss` after a header constant the file works out at startup (under the precompiled header a zero
global always goes ahead of those,
[11-21-0401](2026-11-21-0401-under-the-precompiled-header-no-definition-puts-a-zero-global-after-the-dynamically-initialised-header-constants.md)),
or it's in `.data` among the file's function statics, in the order of their functions, and not with the file's own
`.data`.

**Try:** make it a static of the function that uses it. cl 13 gives each function static a COMDAT section of its
own, laid out after the file's own sections
([11-20-1706](2026-11-20-1706-a-file-scope-global-moved-into-its-function-as-a-static-keeps-cl-13s-bytes-but-needs-its-own-data-row.md)).
datG (#3679) placed three of these, all the same bytes:

- TaskPlayer.cpp's PC-only `fStandUpBlendDelta` (8d2ff0) comes after ProcessPlayerWeapon's and PlayIdleAnimations'
  statics (8d2fe8, 8d2fec) and before ProcessControlAI's (8d2ff4), not with the CTaskSimpleSwim statics at
  8d2fb8-8d2fe8. As a static of `PlayerControlDucked` it lands there:

  ```cpp
  void CTaskSimplePlayerOnFoot::PlayerControlDucked(CPlayerPed *pPlayerPed)
  {
      // .data: PC's blend delta for standing up, where Android has 4.0f. A function-local static: the original has it
      // (8d2ff0) among this file's function statics in function order, ...
      static float fStandUpBlendDelta = 4.0f;
  ```

  Its data row is now the static's name,
  `?fStandUpBlendDelta@?1??PlayerControlDucked@CTaskSimplePlayerOnFoot@@AAEXPAVCPlayerPed@@@Z@4MA`.
- CustomBuildingDNPipeline.cpp's `envMatrixDN[4][4]` (c02c28) is past the header constant at c02c24, so it went
  into `CustomPipeRenderCB`'s `if (envMap)` block, as the car pipeline's matrix already was:

  ```cpp
          if (envMap)
          {
              // ... the original has it after the file's .bss, past the header constant at c02c24, where a
              // file-scope zero global can't go
              static RwReal envMatrixDN[4][4];
  ```
- CustomBuildingPipeline.cpp's `envMatrixBuilding` (c02c70) the same way. Its layout would allow a file-scope global,
  so it rests on DN's case and the car pipeline only, and it is marked for audit.

Where in the function such a static is declared isn't shown by the layout. It renames the static's scope number,
which only the data and alias rows see.

datH (#3687) audited `envMatrixBuilding` and left it a function static by analogy only: cl 13 8-aligns a 64-byte array
in a file's plain `.bss` too (section alignment 2**3), so a file-scope definition ahead of ObjPipeline gives the same
layout at c02c70, and an 8-aligned place alone doesn't show a function static (CustomBuildingPipeline.cpp:369-374).
The `.data` case does decide: TimeCycle.cpp's `TUNNEL_EXTRA_COLOUR` is a const local in Android (TimeCycle.cpp:600), but
PC reads it from memory and has it at 8cdee0, after `GreyValuesDuringDay` (8cded8) among the file's function statics,
so it's a `static Int32 TUNNEL_EXTRA_COLOUR = 9;` of its function (TimeCycle.cpp:781), same bytes.
