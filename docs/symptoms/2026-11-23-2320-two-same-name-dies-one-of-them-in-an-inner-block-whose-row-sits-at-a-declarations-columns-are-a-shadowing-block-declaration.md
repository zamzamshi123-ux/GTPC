# Two same-name DIEs, one of them in an inner block whose row sits at a declaration's columns, are a shadowing block declaration

Family: locals

**Symptom:** libGTASA's DWARF has two locals with one name in one function (rol2's AMBIG groups,
[11-23-1635](2026-11-23-1635-same-typed-locals-androids-drafting-swapped-show-only-in-their-location-lists-so-vote-by-the-def-and-use-rows-lines-and-by-column-only-at-an-arithmetic-operator.md)).
One is at function scope, often with no location, and the other is in an inner lexical block and holds the value
there. Ours declares the name once, at function scope, and assigns it in the block. cl 13 gives the same bytes either
way.

**Try:** declare the name again in the block, where the inner DIE's row has `T x = ` columns. A second DWARF local
declared on the line before, carrying the inlined calls' `call_line`, is an argument the original computed into a
local of its own first. flt (#3982) landed two, splicing the exact landed text (cro4's prelude kit, tab-indented, in
`~/.cache/gtasa-pc/fm/flt/kit/`), all with the same bytes. Each list was re-read:

- `CPopulation::AddPedAtAttractor` (614210) has `pPed` 4828 at function scope with no location, which is the search
  loop's. It also has `pPed` 4853 and `pedType` 4852 in the block over [+0xb0,+0x158). `pedType` is R0 over
  [+0xc4,+0xc8), from `GetDefaultPedType`'s result to the `AddPed` call, and the inlined `GetModelInfo` and
  `GetDefaultPedType` are called from 4852. `pPed` 4853 is R5 from +0xca, `AddPed`'s return. Row 4853:17 is the call,
  three tabs in, which is `CPed *pPed = AddPed(`. So the block now reads

  ```cpp
              ePedType pedType = ((CPedModelInfo *)CModelInfo::GetModelInfo(pedModelIndex))->GetDefaultPedType();
              CPed *pPed = AddPed(pedType, pedModelIndex, effectPos, false);
  ```

  shadowing the loop's `CPed *pPed;` (Population.cpp:2175, 2195-2196). The splice gives 376/376 bytes, both `pPed`
  DIEs and `pedType`'s range exactly. The old text gave one DIE. `CPed *pPed = AddPed(<the call>, ...)` alone gives
  no `pedType`.
- `CTaskComplexGoToCarDoorAndStandStill::ControlSubTask` (64a820) has three `vDiff` DIEs. One is 396, at function
  scope on `vNewTarget`'s line, with no location (`vNewTarget` 396 has ranges). One is 437, in a block, which is our
  block's `CVector vDiff = m_vTarget - vNewTarget;` (TaskCarAccessories.cpp:325). The third is 566, in the
  GO_TO_POINT else arm, where mobile computes a difference that PC's arm doesn't, so it was left. Android has `CVector
  vNewTarget, vDiff;` from its own drafting (b7fa1ca, #700), not a PC-forms wave. Here ours had the inner declaration
  and lacked the outer one. The splice gives the function-scope DIE on `vNewTarget`'s line, so the function's
  declaration is now `CVector vNewTarget, vDiff;` (TaskCarAccessories.cpp:299).
  CVector's inline constructor costs cl 13 nothing.
