# 2026-11-12: branch-structure drafts, second pass (brt2)

The drafts `nearmiss/branch-only.txt` (#2064) lists as off only in branch structure, taken as their claims lapsed.

**Done**
- `CAEPedAudioEntity::UpdateParameters` (4e1180, #124) matching: Android's case order, with the swim wake between the
  jacked-car group and the hit group. The draft had both hit groups first; their bodies are identical, so cl lays them
  out as one block and the asm can't show where the swim wake sat. One store after both arms, a flag set by the arms,
  the arms the other way round and every operand order of the three tests had all stayed 2 bytes off.
- `CTaskComplexEnterCar::GetCameraAvoidVehicle` (63a690, #31) matching: the 16 type tests set a flag and the function
  ends `if (!bAvoid) return NULL; return m_pTargetVehicle;`. The same flag tested the positive way (as an earlier pass
  tried) keeps cl's order.
- `CCarEnterExit::GetNearestCarPassengerDoor` (650bb0, #256) matching: the coach/bus block's door tests set
  `bFreeDoor` and `if (bFreeDoor) { ...; return true; } return false;` follows, which puts the `return true` first as
  the original does. Here the positive polarity is the one; the negative keeps the 55 bytes.

**Left**
- `CTaskSimpleStealthKill::ProcessPed` (62e540, 31 bytes): every head shape falls in one of two families, edi saved at
  entry with the shared `return true` at the end (31) or edi saved late with the `return true` right after the tests
  (308-317); the original has the late save and the block at the end. Forms in its comment.
- `CPedGroupIntelligence::Process` (5fc4a0, 2 bytes): flag cleared, inverted, a counter, do-while, comma init, `else
  continue`: nothing threads the last unrolled pass.
- `sub_710d50` (710d50, 326 bytes): not branch structure (store scheduling); the helpers' statement orders were worse.

**Learned**
- docs/symptoms/2026-11-12-2138-merged-cases-still-set-which-copy-a-third-case-keeps.md
- docs/symptoms/2026-11-12-2139-a-flag-checked-once-orders-the-two-returns.md
- Variant runner: `/home/owner/.cache/gtasa-pc/helpers/brt2/` (helpers/brt/var.py repointed, and the variant files used here).
