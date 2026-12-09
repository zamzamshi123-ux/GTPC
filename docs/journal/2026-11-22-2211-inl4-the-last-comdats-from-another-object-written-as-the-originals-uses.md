# 2026-11-22: #3751 (inl4) the last COMDATs from another object, written as the original's uses

**Done:** of the 19 .text COMDATs `link7.py --compare` said LINK 7.0 would take from another object than the original's
(main 739c0a5c1), 12 now come from the object whose run holds them. No byte changed, and no fragile function moved.
Each change is backed by the copy's place in the original and one more thing
([symptom](../symptoms/2026-11-22-2211-an-inline-copy-in-the-wrong-object-is-a-use-written-out-or-a-use-the-original-didnt-have.md)):

| Copy | Home | Change |
|-|-|-|
| CStreaming::RemoveAnimations 40c1a0 | streaming.cpp | RemoveLeastUsedModel's three `RemoveModel(index + RESOURCE_ID_*)`, after PC's in-place steps, as RemoveTxd, RemoveAnimations and RemoveScript (their copies sit together, 40c180-40c1c0) |
| ~CAEMP3BankLoader 4dfb20 | AEPCBankLoader.cpp | Android's `~CAEMP3BankLoader()` declared, joined by config/aliases as the constructor already is (one more weak external, 45) |
| CPedClothesDesc::GetTexture 474590 | script12.cpp | replay.cpp's StorePlayerClothes reads through GetTextureKeyArray, as RestorePlayerClothes writes |
| CPhysical::GetTurnSpeed 470030 | script11.cpp | its one turn speed read |
| CVector::Magnitude2DSqr 61c0f0 | TaskAttack.cpp | World.cpp's two 2D sums written out, with Diff at function level as the DWARF has it (removes two FAKEMATCH #2933 tags); the env map pipeline's move test as MagnitudeSqr (its comment already said same bytes) |
| CEventSoundQuiet::GetTargetPosAtHeardTime 4abd10 | Events.cpp | CEvent::GetSoundLevel through the getter; Android's `friend class CEvent` removed (the DWARF has no friend and private members) |
| CBaseModelInfo::SetIsBackFaceCulled 5b32c0 | FileLoader_overlay.cpp | BaseModelInfo.cpp's Init sets the flag in place |
| CEntity::SetWasPostponed 542020 | Physical.cpp | SkipPhysics' and ProcessControl's `bWasPostponed = false` |
| CMatrix::GetForward 41bd10 | carai.cpp | streaming.cpp's DeleteRwObjectsBehindCamera reads the camera matrix's `xy` and `yy` (libGTASA's DWARF has no GetForward inlined there) |
| CAnimNameDescriptor::Clear 46a390 | script10.cpp | the default constructor is `{ Clear(); }`, as the DWARF nests it |
| CWeaponInfo::GetReloadAnim 61c180 | TaskAttack.cpp | CTaskSimpleGunControl::ProcessPed's reload test, which with it takes Android's GetWeaponState() (removes FAKEMATCH #2814 there) |
| CWeapon::SetFirstPersonWeaponMode 4411b0 | gamelogic.cpp | CWeapon() calls it, as the DWARF nests it (Weapon.h:84) |

Rows moved with them: config/matched/ and config/labels/ for 40c1a0, 470030, 4abd10, 542020, 46a390, 61c180 and
4411b0, to the files that now emit the copies. reorder.py on the touched files found one better order, TaskAttack.cpp's
(53 to 52). The three forms Android's text lacks went to Almamu/gtasa-android-matching#2709.

**Counts** (`link7.py --compare`, main 739c0a5c1 against the branch): COMDATs from another object 19 to 7 (of 16,174,
16,173 with the implicit destructor gone). Functions out of place 879 to 880: savegame_overlay.cpp +2 (CWeapon's
setter is declared after the constructor), TaskAttack.cpp -1.

**Left (7):**
- GetAnimLoopStart and GetAnimLoopEnd. PlayerPed.cpp's minigun reads are their expansions, and either one alone as a
  call keeps the bytes. Both together pop y early in the later 2D speed magnitude (10 bytes, the x87 budget).
- GetShopLoaded. script.cpp has the copy but no code that reads `ms_shopLoaded`.
- The three DPad JustDowns. Header inlines whose copies are interleaved with Pad.cpp's own functions, and nothing in
  Pad.cpp expands them.
- GetTimeStepInSecondsNonClipped. Timer.h's `(ms_fTimeStepNonClipped / 50.0f) * 1000.0f` fixes it with every byte
  kept, but Camera.cpp's CHandShaker::Process then stops waiting, and Camera.cpp goes from 68 to 82 out of place.

**Learned:**
- cl 13 emits an inline's copy wherever it's used, even where every use is expanded: PlayerPed.cpp's
  GetWeaponAmmo/GetAccuracy/GetMeleeCombo copies have no callers. So a copy's place says which units used it.
- libGTASA's DWARF nesting (an inline inside an inline constructor) is good evidence for that. An inline missing from
  the DWARF isn't, as clang drops one whose code folded into another row.
- A changed nesting of inlines can move a unit's emission order without changing a byte, so measure per object.
- try-func compares against build/gta_sa_original.exe, so after a failed build its verdicts are about the failed
  build (pls's warning). Rebuild a matching tree before reading them.
