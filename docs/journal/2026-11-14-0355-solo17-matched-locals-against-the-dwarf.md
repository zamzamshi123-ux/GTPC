# 2026-11-14: matched functions' locals against the original's DWARF (solo17)

**Done:** a scan of every matched game function's locals against the DWARF in Android's libGTASA.so
(`../gtasa-android/tools/locals.py`) and Android's own source, after #2378 (FireOneInstantHitRound, #2384).

- Of 16,613 matched game functions, 9,294 map to an Android symbol by class and name; 5,049 of those declare a local in
  our source, and 5,018 of them have DWARF and an Android body with the same parameter count to compare. Files other
  agents hold (Camera.cpp, the Audio, script, WaterLevel, Sprite, StencilShadows and Events files, Stats.cpp) left out.
- A local the DWARF has with no location that our code uses: 3,560 at first, so "no location" alone says nothing at
  -O2 (pointers used 80 times have none). Kept only where Android's source declares the local and never uses it: 45.
  Nearly all are code Android's version doesn't have (cdstream, streaming, the frontend, text.cpp's reads: PC code that
  uses a local Android left declared). The real one was #2378's `Temp`. `CPathFind::DoPathSearch`'s `CandidateLink` is
  the other with a live DWARF local in its place (`pLinkAddress`), but the DWARF's form differs by 522 to 1,058 bytes
  and Android's leftover, unused `CandidateLink` reads as the PC form's remains, so it's left as it is (its comment
  already says so).
- A local ours has and the DWARF and Android's source don't: 449. 98 have a comment citing the asm or cl for it, 198
  have an unmatched DWARF local of the same type (a rename), and 104 functions remain with Android's body at least 70%
  the same calls and members. Each had Android's body put in place of ours and compiled: 13 matched (four of them false
  matches, the body swapped being another overload's), and the rest were looked at by hand.
- One local for two roles: no clear case besides #2378. Detected as "assigned twice where the DWARF has another of the
  type", that gives renames and Android's own reassigned names.

**Fixed (the DWARF's form, matching, no tag):** `CTagManager::ResetAlpha`, `CEventHandler::ComputeInteriorUseInfoResponse`
and `ComputeSignalAtPedResponse` (the cast at each use, no pointer local), `CFireManager::GetNumOfNonScriptFires`
(`m_Fires[loop]`, not a walked pointer), `CCarEnterExit::SetAnimOffsetForEnterOrExitVehicle` (Android's reused
`pAnim`/`pAnimBlendHierarchy`/`pAnimBlendSequence`/`pKF`, through `GetAnimSequences()`, whose out-of-line copy the file
emits) and `SetPedInCarDirect` (`CTaskComplexCarDrive *p`), `CPlayerPed::MakeChangesForNewWeapon(eWeaponType)` and
`DoesTargetHaveToBeBroken` (no weapon-type local: `GetWeaponType()`, docs/symptoms/2026-11-14-0354-*; the DWARF's
`fLength`), `CTaskSimpleArrestPed::ProcessPed` (the heading through `m_fDesiredHeading`, no `fHeading`),
`CPhysical::ApplySpringDampening` (no `fLimit`: the limit written in the test and again in the assignment),
`CTaskComplexTrackEntity::CalcTargetPos` (the DWARF's `CVehicle *pVehicle` and `CPed *pPed`, not two `CPhysical *`) and
`CEntryExit::WarpGangWithPlayer` (the DWARF's one `CVector2D vOffset`, not three references).

**Tagged:** #2387, ten functions whose extra local can't go (each tried in Android's form, 4 to 213 bytes off).

**Left:** `CTrailer::ProcessAI`'s `fSteer` (its comment says it's for cl's `fstp st(0)`; #281 is zyqvolt's);
`CAutomobile::BlowUpCarsInPath` (`Collision`, not `i`) and `CVehicle::GetUpgrade` / `GetReplacementUpgrade`
(`RwObjectIdAssoc`, not a struct of their own) match in Android's form, but those files' drafts are zsrv's; carai.cpp's
three `fDistance` returns (SalihOPP's file); `CClothesBuilder::BlendTextures`' channel locals (already #795);
`CWeapon::DoTankDoomAiming`'s `vecShot` (the PC takes the magnitude twice, after a call, so a vector is needed: Android's
`ShotLength` is a later version's); the rest of the 104 are code where Android's body differs elsewhere too.

**Learned:** Android's `== true` on a bool call compiles to `cmp al, 1` with cl, where the original tests `al`; and
where the DWARF lists an inlined getter (`CWeapon::GetWeaponType`), our member read was what needed the local.

**Next:** the 98 locals with a comment citing cl are workarounds too (`CHeli::GenerateHeli`'s `t`,
`CCoronas::Render`'s `SizeY`, `CFont::ParseToken`'s three products and others): they're excluded here, but most have no
FAKEMATCH tag.
