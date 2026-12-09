# 2026-11-11: near-miss vehicle drafts

**Done:** a sweep of the closest vehicle drafts (Automobile, Vehicle, Heli, Planes, cargen, Trailer, QuadBike,
WaterLevel, Transmission, train) with the parentheses search. Matched: `CAutomobile::ProcessControl` (6b1880),
`CVehicle::ProcessBikeWheel` (6d73b0), `CVehicle::UpdateTractorLink` (6e0050), `CHeli::ProcessFlyingCarStuff`
(6c4e60, FAKEMATCH #1776), `CHeli::SearchLightCone` (6c58e0), `CCarGenerator::CheckIfWithinRangeOfAnyPlayers` (6f2f40)
and `CPlane::FindPlaneCreationCoors` (6cd090). Closer: `ProcessBoatControl` (33 → 16 bytes), `DoSunGlare` (44 → 23),
`CTrailer::SetupSuspensionLines` (38 → 25).

**Learned:** docs/symptoms/2026-11-11-1853-parentheses-moves-come-in-pairs-and-the-inverse-mass-sum.md. ProcessBikeWheel
needs eBikeWheelSpecial's last four values in the matching build, which flipped PedGroup's pad-tuned
`AllocateDefaultTasks` (5f8180): its pad went from 3 to 63 (mod 64).

**Next:** ProcessWheel, UpdateTrailerLink, AddSingleWheelParticles, AddWheelDirtAndWater, QuadBike's ProcessControl
and CalculateWavesForCoordinate didn't move with parentheses; their comments say what was tried.
