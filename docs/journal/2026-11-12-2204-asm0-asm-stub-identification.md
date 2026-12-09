# asm0: plain-asm stubs from AnimBlendAssocGroup.cpp to Dummy.cpp (asm0)

**Done:** 15 of the 115 asm functions in nearmiss/asmleft0.txt now match:
- byte-identical copies their files already emitted: `CAEPedAudioEntity::IsInitialised` (5de980, Ped.cpp),
  `CVehicleModelInfo::GetHandlingId` (447080, garages.cpp), `CAESound::GetBankSlotID` (4e6b40,
  AEPoliceScannerAudioEntity.cpp), the implicit `CSphere()`/`CBox()` (40f010/40f020, ColModel.cpp, by elimination: the only
  unplaced `return this` functions of the only compiled object that emits them first).
- Android's inlines added or used: `GetVehicleColour` (447090, garages.cpp, between GetHandlingId's and
  SetComponentsToUse's copies as the header declares them), `CPhysical::GetTurnMass` and
  `CVehicleModelInfo::GetNumPossibleColours` (4745d0, 4746d0, script12.cpp), `CPedIntelligence::GetMaxNumPedsInRange`
  (4893f0, script6.cpp's case 1152), `CWeaponInfo::IsWeaponFlagSet` written `? true : false` (454910, pickups.cpp).
- `CAEFrontendAudioEntity::Terminate` (4dd430), the first function of Android's file; `CAECutsceneTrackManager`'s inline
  constructor and destructor (4dbe50, 4dbe60), brought out by its global.

**Learned:** see the two symptom files of this time (LoadStats is count-fragile; the first-definer filter).

**Left, identified but blocked by ProcessArrestCamOne's (518500) symbol count:** 441420 (where Android has
`CGameLogic::Disable2ndControllerForDebug`; PC's body is IsCoopGameGoingOn's), 49d210 (`CTimeCycle::GetLightsOnGroundBrightness`,
trafficlights.cpp's DisplayActualLight writes it out), 4ce880/4ce8a0 (`CAnimBlendSequence::IsFlagSet` with `? true : false`
and `HasBoneTag()` as `IsFlagSet(SEQ_HAS_BONETAG)`; the invented KeyFrames* getters must stay, as
`CAnimBlendHierarchy::MoveMemory` only matches through a bitfield getter). 410320 is `DoesItOwnTheColModel` read as a
bitfield. Busy units (Camera.cpp, carctrl.cpp, script.cpp, pathfind.cpp, Collision.cpp, Vehicle.cpp) were skipped; their
copies have candidates in `/home/owner/.cache/gtasa-pc/helpers/asm0/cands2.txt` (ASin/ATan/ATan2/Max at 4207a0-420800, Tan/SetNear/FarClipZ at
5096f0-509750, GetSunCore* at 6d0a90-6d0ab0, GetComponentsUsed 6d0ad0, NoSupportRequired 6d0af0).

**Next:** the blocked ones once 518500 gets headroom (a pad or a moved literal in Camera.cpp).
