# 2026-11-14: tails, drafts whose masked diff is shared tails (blocks log `merge tail` / `twin`)

## Done

- **CRunningScript::ProcessCommands1900To1999 (46b460)**: from 0x60 bytes too long and 3921 differing bytes to the
  original's size and 160 bytes, all register rotation in a few small cases from 1923 on. Still a draft.
  - 1988 and 1990 pass their matrix as `pObj->SetMatrix(&temp_matrix);`, an implicit conversion through matrix.h's
    `CMatrix(RwMatrix *, bool = false)`: only an implicit conversion's temporary is pushed with `lea` after its
    constructor, as the original's are (symptom of this time). 1988's tail then cross-jumps into 1990's destructor call,
    and 1990's `return 0` becomes the copy the early returns go to, which put back three GivePedScriptedTask joins and
    the 1985/1903 cross-jump with no change to those cases: the one case that decided the rest.
  - 1900 stores inside `if (ZoneIndex >= 0)` (Android's line table), so its failure jump is `twin`-retargeted into
    1990's copy instead of merging into the empty cases' one.
  - 1969 works out the window index in each arm into ActualIndex, so the two arms' bodies merge (symptom of this time),
    with Android's `> 0` and the abs comparison the original's way round; 1958 returns from each arm; 1920 uses
    Android's declared-but-unused `fDistance`, which gives it the original's slot (a separate variable from the pitch
    case's temp_float, which keeps [esp+10h]).
- CCutsceneObject::ProcessControl also matches written `*m_pMat = RwFrameGetLTM(m_pFrame);` with the default argument
  (not changed here: its block form matches too).

## Looked at, not changed

- 627600 LookForTarget: by the cross-jump rule a copy right after an unconditional jump always goes when it has an
  identical partner, and FIXED_LHS/FWD/BAK each merge into the last identical copy as in the original; nothing found
  that leaves FIXED_RHS's `mov al, 3; jmp` without a partner.
- 4e2ee0 CAEPedAudioEntity::Service: no merge lines involved; its gap is x87 copy propagation (earlier notes).
- 63e990 CreateNextSubTask: the masked diff is register rotation; its merges are `sunk` ones into the epilogue.
- 612f90 ChooseCivilianOccupation: if-conversion before block layout, so the blocks log doesn't reach it.

## Learned

- When a switch's tails go to the wrong copy, look at what stops two cases' tails being the same instructions
  (an argument register) before trying case order: one register difference in 1988 moved every early return.
- `twin` retargets: a test whose failure falls to the case's own `return` gets its jump moved into the copy cross-jumping
  compares it with, without merging; an early `return` of its own merges instead.
- Helpers: /home/owner/.cache/gtasa-pc/helpers/tails/ (lc.sh logging compile, mr.sh masked rank of one unit, side.sh,
  realdiff.py filters a try-func --diff down to real instruction differences).
