# 2026-11-29: #3750 (own4) the last four own functions in place by three accepted FAKEMATCH forms

**Asked (maintainer, 2026-11-29):** the user accepted the three forms that own4's
[earlier entry](2026-11-29-0500-own4-the-last-four-own-functions-out-of-place-no-backed-form-three-invented-ones-measured-and-one-cause-for-taskanims-and-pathfind.md)
(#4364) measured as FAKEMATCH: T (Timer), A (TaskAnims) and S (StencilShadows). The job was to land them, each tagged under
a cleanup issue of its own, and to confirm that `link7.py --compare` shows 0 own functions out of place.

**Done.** The three forms are in, each one tagged `// FAKEMATCH (#N): …` with what's invented and why:

| form | where | cleanup issue |
|-|-|-|
| T: CMaths::Min written out as an if/else (the DWARF has Min inlined) | CTimer::UpdateVariables, Timer.cpp | #4373 |
| A: `if (0) UseFatHands(NULL);`, a dead forward call that holds the destructor one round | ~CTaskComplexPlayHandSignalAnim, TaskAnims.cpp | #4374, with the RemoveAnimations-wait lead that could replace it |
| S: `if (0) GetStencilShadowDistSq(..., *pointOut);`, a dead call to the held static | CStencilShadowObject::Init and Shutdown, RenderStencilShadows, StencilShadows.cpp | #4375 |

Each issue says what's invented, what the DWARF or libGTASA has (Timer, TaskAnims) or why there is none (StencilShadows
is PC only), and what would retire the tag.

## Numbers

| main 243b43836 → this branch | own out of place | copies (seq2) | LINK 7 image, bytes differ (patched) |
|-|-|-|-|
| measured | 4 → **0** (0 of 473 objects) | 182 → 181 | 38,141 → **32,361** (36,595 → 30,815) |

- `.text` in place goes 0x4239e6 → 0x424f20 (99.31% → 99.43%), and `.rdata` 99.68% → 99.71%.
- bssdump: 0 of 473 objects differ.
- Every function's bytes are the same: the build `matches` and try-func `--all` reports 0 failed.
- count-windows: StencilShadows' 710d50 still matches at -8..+8.
- No header changed, so no other unit's count moves.

So #4308's condition holds: **0 own functions out of place**. What's left for LINK 7 is copies.

Gates: see the pull request. Kit: scratch `own4/` (measure.sh, gates.sh, ut.py), backed up in
~/.cache/gtasa-maintainer/own4/.
