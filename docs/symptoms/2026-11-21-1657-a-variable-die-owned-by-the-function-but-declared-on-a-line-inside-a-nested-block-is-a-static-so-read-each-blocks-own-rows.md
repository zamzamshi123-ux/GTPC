# A variable DIE owned by the function but declared on a line inside a nested block is a static, so read each block's own rows

Family: locals

**Symptom:** libGTASA's DWARF has a variable as a direct child of the subprogram, not of any `DW_TAG_lexical_block`,
but its `DW_AT_decl_line` falls inside a loop or an `if` block of the function. Ours (or Android's) has it as a plain
local, or as a file-scope global PC reads from `.data`/`.bss`.

**Try:** call it a function-local static and declare it at that line, inside that block. clang keeps a plain local in
the lexical block it was declared in, and hoists only a static to the function
([11-20-0715](2026-11-20-0715-a-no-location-dwarf-variable-listed-before-the-parameters-is-a-function-local-static-whose-scope-the-dwarf-cant-show.md)).
So a function-level DIE on a line inside a block can only be a static. With DIE order it settles static or local even
when no located variable comes after it (lds8, #3709). Two cases where it settled one:

- CWaterLevel::RenderWater's unused `TweakDist` (DWARF 2142, inside the sea-bed loop; ours WaterLevel.cpp:1314-1316).
- nol5 (#3714) ran it over every mapped cl 13 function and moved PedIK.cpp's two file statics into their functions:
  - `TEST_ABS_FOR_HIPS`: DIE in PitchForSlope, line 504 inside the block that runs [499,565], after `fHipAngle` (502)
    and `fApplyAngle` (503). Ours is at PedIK.cpp:412.
  - `bTestMoveNeck`: DIE ahead of RotateTorsoForArm's parameter, line 393 in the `if` block. Ours is at
    PedIK.cpp:306.

  Both are the same bytes. PC reads both from memory, so each needed its own data row
  ([11-20-1706](2026-11-20-1706-a-file-scope-global-moved-into-its-function-as-a-static-keeps-cl-13s-bytes-but-needs-its-own-data-row.md)).

To find "inside a nested block" by script, take a block's line range from its **own** main-file rows. Leave out every
inlined call's address ranges inside it (their rows are the callee's lines, or the call line repeated), and leave out
the function's opening row. A loop block whose range starts at the function's first instruction (+0) otherwise takes
in the opening row, and its range swallows every declaration above the loop. Most of nol5's raw hits were that case.
nol5's kit does it: `~/.cache/gtasa-pc/fm/nol5/kit/fixb.py` (block ranges) and `chk.py` (the rule). A variable that's
only on an inlined function's concrete DIE is the same kind of static
([11-21-1655](2026-11-21-1655-a-no-location-variable-only-on-the-concrete-die-of-a-function-with-an-abstract-origin-is-a-static.md)).

What the static costs still has to be measured
([11-20-0716](2026-11-20-0716-what-a-dwarf-function-local-static-costs-under-cl-13.md)). PlayerControlDucked's
`TEST_PLAYER_BLEND_RUN_FROM_DUCK_SPEED` is a static by DIE order, but PC stores 1.5f as an immediate, so it stays a
local with an RV note (TaskPlayer.cpp:1162-1164). osw.cpp's `memFuncs` (a DWARF function static of
psGetMemoryFunctions) stays in the file's ordered `.data` block (8d6214-8d624c): cl would emit a function static's own
section ahead of that block.
