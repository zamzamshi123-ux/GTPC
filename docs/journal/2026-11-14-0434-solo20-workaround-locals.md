# 2026-11-14: matched locals whose comments cite cl, against the DWARF (solo20)

**Done:** went through the untagged locals of solo17's scan (journal 2026-11-14-0355) that neither Android's text nor
the DWARF has by name and whose comment cites the asm or cl, plus those the brief named (`GenerateHeli`'s `t`,
`CCoronas::Render`'s `SizeY`, `ParseToken`'s products, `CTrailer::ProcessAI`'s `fSteer`). The scan's other "cited" rows
are already tagged (the nUnused pads, #2387's ten), PC-only bodies whose locals the comments don't put down to cl
(`CPlantMgr::Render`, `CMenuManager::AdditionalOptionInput`'s texts, the two `CustomPipeRenderCB`s' SDK copies), Stats.cpp
(left alone, next to the pad) or `mov eax` matches in osw.cpp's asm. Each function was tried in Android's form and with
the DWARF's locals.

**Removed (Android's or the DWARF's form matches):**
- `CCheat::MayhemCheat` (439b20) `j`: the DWARF's one `i`, declared in the `for` and assigned again for the pool loop
  (docs/symptoms/2026-11-14-0434-a-for-counter-*). Android's text declares a second `int i` (115 bytes off).
- `CTrailer::ProcessEntityCollision` (6cffd0) `i2`: a second `for (int i = 0; ...)`, as the DWARF's two blocks have.
- `CGangWars::StartOffensiveGangWar` (446050) `pZoneInfo`: Android's static throughout.
- `CRenderer::RenderEverythingBarRoads` (553aa0) `camMode`: Android's test, reading the camera's mode each time.
- `CControllerConfigManager::AffectControllerStateOn_ButtonDown` (530ed0) `Mode`: the mode read at each compare.
- `CTaskSimpleFight::GetHitLevel` (5bd360) `FirstChar`: `pString[0]` at each compare.
- `CGarages::PrintMessages` (447790), the third arm's `pText` (see below for the other two).

**Kept as the original's, in the DWARF's form (comments now say so):**
- `CGarages::PrintMessages` (447790): the three `pText` are the DWARF's one `pString`, declared at the top of the block.
- `C_PcSave::PopulateSlotInfo` (619140): `pCorruptText` is the DWARF's `TempCorruptedMessage`; `SaveTime` stays, a
  16-byte copy the original makes (287 bytes off without it), in PC-only code.
- `CTaskComplexPlayHandSignalAnim::~CTaskComplexPlayHandSignalAnim` (61bdf0) `pBlock`: in the DWARF, both arms.
- `CPhysical::RemoveAndAdd` (542560) `pNodeToDelete`: the DWARF's block-local `pOldInfoNode`, with the block's own
  `pList` and `pNode`.
- the three `CTaskInterior*::ProcessPed` (676d30, 6772e0, 677920) `angle`: the DWARF's `heading`, set to the angle and
  then limited. Android's nested form is 238, 29 and 30 bytes off.
- `CMenuManager::CentreMousePointer` (57c520) `HalfScreen`: its own slots (35 bytes off straight into lastMousePos, 8
  through Point); Android's build has no body, so the DWARF can't say. Comment only.

**Tagged:** #2396 (seven float locals kept on the x87 stack: GenerateHeli's `t` 101 and `z` 251, UpdatePercentages'
`PercCops` 430, ProcessLineSegment's `Val` 404-422, CDoor::Process's `fAngle` 204, RestorePlayerStuffDuringResurrection's
`Heading` 226, CTrailer::ProcessAI's `fSteer` 6); #2397 (five locals that order an argument, an operand or a load:
CCoronas::Render's `SizeY` 10, ParseToken's three products 10, AimGun's `fFrontAngle` 276, CTrailer::PreRender's `fAngle`
13, CPlane::VehicleDamage's `pEntity` 53).

**Learned:** solo17's scan matched locals by name, so a DWARF local under another name, at a block's top or in another
role (`pString`, `TempCorruptedMessage`, `pOldInfoNode`, `heading`) read as "not in the DWARF": read the whole listing
before calling one a workaround (docs/symptoms/2026-11-14-0434-a-local-the-asm-needs-*). Several comments were stale:
four of the locals had no reason left. An inline Max with a named local in its body matches GenerateHeli with Android's
text, but that body for CMaths::Max and Min makes 237 matched functions differ.

**Decided:** #616's and #695's float locals (PopCycle, the occluder), closed as the original's from the asm, are tagged
again: the DWARF, which lists every declared local, has none of them.

**Next:** #2387's two `CTaskInteriorGoToInfo` angle locals may be the same `heading`-style local as the ProcessPeds';
#2396 and #2397 for a natural form.
