# The precompiled copies' bounds are the units' IL, not the .pch's: no content change to the .pch meets more than half of them

Family: tools

**Symptom:** pchc's bounds ([11-27-1142](2026-11-27-1142-a-precompiled-copys-place-in-the-original-bounds-its-pch-offset-by-the-units-records-around-it-and-no-list-meets-every-units-bounds.md))
put a precompiled copy's `.pch` offset between two of its unit's own records, and our offsets miss most of them
(87 of 330 met on main b747ec54c). Our precompiled headers lack bodies libGTASA's DWARF has (CTimer::GetDebugTimer,
CDraw::InitialiseFog, CTagManager::CreateTagPipeline). Would restoring them, as a set, move the `.pch` records to where
the bounds want them?

**Try:** price the `.pch` side alone before editing headers, from the bounds file (`bounds.py`'s third argument).
- **What moves a `.pch` offset.** Only bodies: every inline body in the precompiled headers has a record, used or not,
  and a body-less declaration moves nothing (a scratch `static uint32 GetDebugTimer();` left all 50 of script.cpp's
  `.pch` offsets as they were; `{ return 0; }` moved every later one 0x56 on). The unit's own records don't move.
- **Ceilings** (pch7's `fit.py`, `fit2.py`, `unitfit.py`, on main b747ec54c's 330 rows):
  - bodies added anywhere in the `.pch` (each record moves on by what's ahead of it, never back): at most **102**;
    with no more than 0x400 bytes of added IL (about ten one-line bodies), **88**;
  - any re-offsetting that keeps the records' order (bodies added and removed anywhere): **174**;
  - one shift per header with the headers in any order: 224, if the headers could overlap;
  - one constant shift of each **unit's own** IL, the `.pch` as it is: **229**. Whole units fit that way: AESoundManager
    24 of 26 at +0x9a0, AECollisionAudioEntity 9 of 9 at +0x1152, Collision 7 of 7 at +0xdd4, CustomBuildingDNPipeline
    12 of 12, PC_PlantsMgr 6 of 6 at -0x11c3.

  So the contradictions are between units, each wanting its own IL ahead of the copies longer or shorter by its own
  amount. Missing `.pch` bodies can explain at most 15 rows.
- **What a `.pch` body costs.** A caller (or a unit's header inline) whose `ex` offset is below an inline's `.pch` offset
  is held to the end ([11-25-1428](2026-11-25-1428-a-precompiled-inline-holds-its-caller-when-its-offset-in-the-creators-il-is-past-the-callers-offset-in-the-units.md)),
  and some of our margins are small. Placeable.h's GetPosition, which inlines matrix.h's precompiled GetTranslate
  (0x4c43), is at 0x4c6d in World.cpp and TaskGangs.cpp and 0x4cbd in GenericGameStorage.cpp. GetDebugTimer alone (+0x56)
  held 11 of World's own functions and 12 of TaskGangs'. With InitialiseFog too (+0xa5), GenericGameStorage's
  DoGameSpecificStuffAfterSucessLoad was held. A body backed for one of Ped.h's headers, `~CAEPedWeaponAudioEntity() {}`
  (+0xa3 ahead of Placeable.h), gave World and TaskGangs the room back. CreateTagPipeline can't be used anywhere in
  tag.cpp: its record is at 0xbea3 and tag.cpp's functions end at 0xb000, so its caller is held wherever it is. The
  original has the copy first in tag.obj, so its tag.cpp had at least 0x2fa0 more IL ahead of its functions.
- **Before adding a `.pch` body**, list each unit's margin above it: `waits.py` (pchc's kit) on the units that reach
  the records after it prints every `HELD?`. A body that holds nothing costs only its count.

Kit (scratchpad/pch7/, backed up to ~/.cache/gtasa-maintainer/pch7/): `fit.py BOUNDS [CAP]`, `fit2.py BOUNDS`,
`unitfit.py BOUNDS`, with pchc's `gatherall.py`, `bounds.py` and `waits.py` (ROOT set to the worktree), `cmpseq.py A B`
(seq2 files per object) and `measure.sh TAG [nobuild]`.
