# 2026-11-16: locarg, #2788's location-list lever over the drafts and tagged functions

**Done:** swept #2788's lever (a local Android never sets, or our text lacks, whose libGTASA location list covers a call
argument or an expression) over the 27 unheld game drafts and the 179 FAKEMATCH-tagged functions with a libGTASA copy.
Two kept, both still matching:
- 48b590 `CRunningScript::ProcessCommands1200To1299`: Android's unused `AmmoTotal` is in r1 at the ammo load before
  the ScriptParams store, so case 1208 now sets it and stores it after the weapon type. Set and read, it's one more
  symbol, and #2351's pad drops from nine ints to eight (seven is 375 bytes off). The tag stays.
- 5965e0 `InteriorGroup_c::SetupHousePeds`: Android's `randNum` local and if/else (randNum in r1 at the `> 50` test)
  in place of our ternary, same bytes. #2103's GetRandomTrueFalse forms are still 304 bytes off with it.

**Learned:** most locals our text lacks that have ranges are mobile-only code: touch widgets, LOD atomics, the
rewritten TestSphereTriangle, the height-scaled sky polys and the safe-area subtitles. The rest are objects or
out-parameters. ProcessDummyJet's and ProcessPlayerJet's lists show fSpinNorm holding the clamped ratio and fSpinNorm2
the value passed, with FreqAdd and fStalledVolume set to 0. Every form of that which matches still needs #2329's
brackets.

**Next:** CamControl (527fa0, held by cc2) has the #2788 shape. Android's `VehicleApperance` local is in r0 between
GetVehicleAppearance and the inlined GetArrPosForVehicleType, and our line 11557 passes the call directly. The
candidate table is in nearmiss/locarg.txt.
