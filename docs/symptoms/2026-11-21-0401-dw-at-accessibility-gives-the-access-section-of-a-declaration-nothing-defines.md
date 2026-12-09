# `DW_AT_accessibility` gives the access section of a declaration nothing defines

Family: classes

**Symptom:** a member function that's only declared (a payment for a count window, or a declaration Android's header
has and no unit defines) sits under `public:` or `protected:`, and nothing shows which: an undefined declaration emits
no symbol, so the mangled names' difference (`SAXXZ` public, `KAXXZ` protected) links nothing.
`CCheat::GenerateCheatHashKeys` was under `public:` (#3646, a payment, #3499, for Stats.cpp's window at 55a780).

**Try:** read the declaration's `DW_AT_accessibility` in libGTASA's DWARF: `DW_ACCESS_protected` at cheat.h:324 for
this one, and Android's header has it after `protected:` too (cheat.h:129-130, with `DoDebugCheats`, then `public:`).
aud11 (#3655) moved it there, same bytes:

```cpp
    // libGTASA's DWARF declares this (cheat.h:324, protected), as Android's header does (its cheat.h:129-130); no
    // libGTASA unit defines it, nor does PC: a payment (#3499) for Stats.cpp's count window (55a780), ...
    static void GenerateCheatHashKeys();

public:
```

An access specifier adds no symbol and no count, so moving a declaration between sections is free; the DWARF says
where it goes.

**No attribute means the class's default (nmx #3754, aud19 #3761).** In a `DW_TAG_class_type`, a member with no
`DW_AT_accessibility` is private. That's DWARF's default for a class. A `DW_TAG_structure_type`'s default is public.
Only the members that differ from the default carry the attribute. libGTASA's `CCustomBuildingDNPipeline` has
`m_fDNBalanceParam` with none, so it's private, and `GetDNBalanceParam` with `DW_ACCESS_public`. The same goes for
`CVisibilityPlugins::ms_weaponPedsForPC` in Main.cpp's and Renderer.cpp's units. For a data member that something
defines, access does change the decorated name (`@@2` public, `@@0` private), so a unit that declares the class
locally with the wrong section refers to a symbol the owner doesn't define, and needs an alias row. nmx made Main.cpp's
and PopCycle.cpp's local classes private, and PopCycle reads through `GetDNBalanceParam()`. Main.obj's
`?ms_weaponPedsForPC@CVisibilityPlugins@@0V...` and PopCycle.obj's `?m_fDNBalanceParam@CCustomBuildingDNPipeline@@0MA`
are now the names VisibilityPlugins.obj and CustomBuildingDNPipeline.obj define, and both alias rows went.

**A member that libGTASA declares protected or private wasn't read from another class (gvm, #3933).** The attribute also
says which reads the original could compile. libGTASA has `CPed::m_pPedIntelligence` as `DW_ACCESS_protected`
(Ped.h:670, `llvm-dwarfdump --name=m_pPedIntelligence`). So a task that reads it directly isn't the original's text,
unless the task is a friend. The original read it through `GetPedIntelligence()`.
`CTaskSimplePlayerOnFoot::PlayerControlFighter` (687530) reads it from outside CPed, and libGTASA has
`GetPedIntelligence` inlined-call records at 1022 and 1219. Our headers make the member public, and with the getter at
1022 cl 13 is 1131 bytes off from +20, so the two reads stay members, tagged #3818 (TaskPlayer.cpp:891 and 1051 (at
4ffae0bf3)). `m_pEntLockOnTarget` is public (Ped.h:770), so the function's four `GetWeaponLockOnTarget` sites rest on
their records alone. Check the attribute before landing a member spelling of a getter site from another class. An r15c
splice of a member spelling into Android's file needs `-fno-access-control`, because Android's headers keep the sections
(gvm's `kit/acc.sh`).

**The access level picks the sites, not the spelling (acc, #3950).** acc checked every direct member access in our cl
13 code against libGTASA's levels, using a clang AST (`~/.cache/gtasa-pc/fm/acc/accscan.py`, with the DWARF's class
table from `dwclasses.py`). gvm's sites all hold. Each of those members is public in the DWARF, or, for
`CTaskSimpleHoldEntity::m_pHoldEntity` (protected), is read from a member of its own class. A forbidden access still
doesn't mean the original called an accessor, because libGTASA's DWARF has no `DW_TAG_friend` at all (`llvm-dwarfdump
--debug-info | grep -c DW_TAG_friend` gives 0). The reading class may have been a friend. So acc changed a site only
where the row's columns, an r15c splice or Android's from-source text show the accessor there. That gave eleven
accesses in six files, all with the same bytes. The column evidence is in
[11-23-1635](2026-11-23-1635-a-reference-accessor-of-a-global-object-leaves-no-inlined-record-so-only-the-columns-shift-shows-it.md).
The two PC-only sites have no libGTASA copy, so acc rested them on the access level and on the class having only one
accessor for the member: `_IsLocTriVisible`'s `GetInverseMatrix()`/`GetMirrorInverseMatrix()` (PC_PlantsMgr.cpp:218,
224) and `LoadSettings`' `CRenderer::SetLodDistanceScale` (Frontend_PC.cpp:314). aud35 (#3963) found more for both.
libGTASA's own CMenuManager writes `ms_lodDistScale` through the setter, with inlined `SetLodDistanceScale` records at
Frontend.cpp:2203 and 2637. The two-test idiom in `_IsLocTriVisible` is the one in the `CCamera::IsSphereVisible(posn,
radius)` inline of Android's Camera.h. That inline (Android's Camera.h:932, 935) passes `&GetInverseMatrix()` and
`&GetMirrorInverseMatrix()`, and came in with d5c3ecf, "IsSphereVisible as the DWARF shows it". So the access level
alone doesn't back a PC-only accessor. The class's own mobile code using it, or a DWARF-backed inline of that class
using it for that member, does
([11-23-1817](2026-11-23-1817-a-file-local-body-for-a-header-inline-is-backed-only-while-that-file-is-its-only-user-so-a-second-user-tags-the-copies-and-keeps-the-reads.md)).

The other 290 forbidden accesses stay as they are, and `final.tsv` in the same folder lists them all. In 101
`m_cameraMatrix` sites no column lies right of the member, so nothing shows its length. `CScriptedBrainTaskStoreEntry`'s
DWARF class has no accessor at all. At some sites PC's bytes rule the accessor out (RV). `CPed::m_eMoveState` has no
attribute in libGTASA's `DW_TAG_class_type` CPed (Ped.h:679, at 0x450), so it is private on mobile. But PC's
`CPed::SetMoveState` is out of line (5dec00), and PC's 20 stores to the member are direct, so on PC they can't have
gone through the setter (the existing comments at phones.cpp:66 and PlayerPed.cpp:839 say so). acc also listed 282
members that our headers declare at another level than the DWARF (`final-hdr.tsv`) and changed none of them.

**The labels themselves (acc2, #3994).** acc2 put 257 of acc's 282 members at the DWARF's level (239 public to
private or protected, and all 18 of `CGangWarsSaveStructure`'s private ones to public), changing only access labels:
a label right above a run is rewritten or dropped, otherwise a new label goes above the member and its comment lines.
No member moves, so the layout can't change, and `build.py` still matches. Three things came with it:

- **A label costs 0 symbols, and a friend costs 1 until its class is declared.** With all 257 moves, every one of
  Stats.cpp's 575 keys stayed put. `friend class X;` costs 1 where X isn't declared yet in that stream and 0 where it
  is: in Stats.cpp's stream `friend class CCarCtrl;` (ColPoint.h) and `friend class CRunningScript;`
  (VehicleModelInfo.h) are +1 each, and CPed, CVehicle, CEntity and CStreamingInfo cost 0, which fits the CPed friend
  in [11-23-1300](2026-11-23-1300-a-declaration-costs-one-plus-its-parameters-named-or-not-and-keyframesinblocks-plus-one-fits-anywhere-ahead-of-weather-h.md).
  Stats 55a780 has no upward room, so with that +2 the build differed at 55a780 and 51a740, and those two friends,
  and the members they would have covered, were left out. libGTASA has no friend records, so a friend rests on
  Android's header: acc2 added Android's `friend class CStreamingInfo;` (CStreaming), `friend class CVehicle;`
  (CVehicleModelInfo) and `friend class CEntity;` (CCamera), each measured at 0 on the fragile streams first.
- **A static data member's access is in its decorated name.** MSVC writes `@@2` for public, `@@1` for protected and
  `@@0` for private, so moving 93 statics renamed them in 200 rows of `config/aliases/` and `config/data/` (75 files,
  names only). A static that `config/matched/` names, such as an `_$E` dynamic-initialiser key, can't move:
  `CAnimManager::ms_aAnimations` and `CExplosion::m_ExplosionAudioEntity` stay where they were.
- **What stays.** 24 members kept our level: an outside reader with no Android friend (replay.cpp's 73
  `m_cameraMatrix` reads, `CScriptedBrainTaskStoreEntry`'s members), a friend that costs Stats a symbol (`CColPoint::
  m_vecPosition`, `ms_linkedUpgrades`), FAKEMATCH or RV sites (`m_pPedIntelligence`, `m_eMoveState`, `ms_SinTable`) and
  the two `config/matched/` names. A `clang -fsyntax-only` pass in MSVC mode over every src/Game unit finds the outside
  reads that a new label breaks. The tool is `~/.cache/gtasa-pc/fm/acc2/relabel.py`, and the table is in
  `~/.cache/gtasa-pc/fm/acc2-result.txt`.
