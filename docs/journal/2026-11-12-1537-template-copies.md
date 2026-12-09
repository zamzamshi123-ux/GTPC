# 2026-11-12: Template copy order on other template families (tmpl)

**Done:** applied #2020's template copy order (symptom 2026-11-12-1459) to every untried slot within six slots of a matched
template instance (`helpers/tmpl/near.py`) and to every byte-equal template candidate the windowless sweep finds. One
match: MemoryMgr.cpp's `CStack<int, 16>` constructor (`72f5d0`), brought out by defining `CMemoryMgr::m_idStack` as Android
does (symptom 2026-11-12-1537: cl folds its initialiser into data but keeps the constructor's copy).

**Decided:** the template families are nearly exhausted outside busy units; left:
- `49caaf` (stuntjump.cpp): `CPool<CStuntJump>`'s deleting destructor `??_G?$CPool@VCStuntJump@@V1@@@QAEPAXI@Z`, which our
  object writes in the original's place (after `CStuntJumpManager::Init`). The functions.csv row starts one byte early
  (`49caaf`, size 97) because the SecuROM-moved Init's last byte (`51`) is counted in it; the function is `49cab0`, 0x56
  bytes. Needs the row moved to `49cab0` (maintainer's).
- `53c4e0` (Game.cpp, `_Ptr_cat<const CTask *>`) and `5eccb0` (PedAttractor.cpp, a vector piece between `_Xlen` and `_Buy`):
  PedAttractor.cpp holds the same `_Ptr_cat` name at `5e9f10` and is being worked on (na6); both copies exist in the exe,
  so one of the two names is wrong.
- `4c5930` (`ret` after `~CVehicleModelInfo` in ModelInfo.cpp's run): no Android inline found that is empty there
  (not `~C2dEffect`: there is no `~CStore<C2dEffect>` in the original).

**Next:** the stuntjump row move; PedAttractor's `_Ptr_cat` names once it is quiet. Helpers: `/home/owner/.cache/gtasa-pc/helpers/tmpl/`.
