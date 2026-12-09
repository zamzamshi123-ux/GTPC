# A no-location variable only on the concrete DIE of a function with an abstract origin is a static

Family: locals

**Symptom:** a function was inlined somewhere in libGTASA, so its DWARF has two DIEs for it: an abstract one
(`DW_AT_inline`) and the out-of-line copy's concrete one (`DW_AT_abstract_origin` pointing back). A variable with no
location is in one and not the other, and the DIE-order rule
([11-20-0715](2026-11-20-0715-a-no-location-dwarf-variable-listed-before-the-parameters-is-a-function-local-static-whose-scope-the-dwarf-cant-show.md),
[11-21-1433](2026-11-21-1433-in-a-parameterless-function-fnscope-noloc-calls-every-no-location-variable-a-static-so-split-them-by-die-order.md))
has nothing to order it against, because the function takes no parameters or the variable is alone.

**Try:** look at which DIE has it. clang puts a function's statics on the concrete DIE only and its plain locals on
the abstract one. So a no-location variable that's
only on the concrete DIE is a function-local static, and one on the abstract DIE is a plain local (aud16, #3708):

- **CWaterLevel::HandleBeachToysStuff** (WaterLevel.cpp:3178-3186): the concrete DIE lists `bIsFirstBall` (6022) and
  `prevBeachBallCreatedPos` (6023) ahead of `PlayerPos`, and the abstract DIE has only `PlayerPos`. That backs nol4's
  `static bool bIsFirstBall;` (#3706) more strongly than its DIE-order reading did.
- **CCheckpoints::Render** (specialfx.cpp:2348-2350): `pCP`, the function's only variable, with no location. It's on
  the abstract DIE (0x012033b5), so it stays the plain local nol3 added (#3703), even though there's nothing to order it
  against.

nol5 (#3714) ran the rule over all 9443 mapped cl 13 functions (`~/.cache/gtasa-pc/fm/nol5/kit/chk.py`, rule c): 16
functions with an abstract origin have concrete-only variables, every one is already a static in ours, and none of
their abstract-DIE variables is a static in ours. So nothing is left to change, but use the rule before you go by DIE
order when a function has both DIEs.
