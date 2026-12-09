# 2026-11-10: CPopulation::AddToPopulation as a draft

**Done:** #245's last function in asm, `CPopulation::AddToPopulation` (`614720`, 4688 bytes), is a draft at the end of
Population.cpp in its own `#ifdef NONMATCHING` block, from Android's with PC's differences read off the asm. It needed
one alias by hand for the non-matching link, `CPedGroupPlacer::ComputeRandomisedGangSize` (`dummy_610DB0`).

**Learned:** the original inlines all of `PlaceCouple` here, and cl won't
([the symptom](../decompiling.md#calls-and-inlining-calls)). PC has no
look-ahead along the player's car's speed, no mobile visuals setting and no hospital multiplier; it tests the wanted
level as `> 2`, sets `bMoreCopsNeeded` and `pFirstPed` where they're declared, and lets an out-of-hours sunbather clear
`bGoAhead` rather than return. The cop checks are inlined `HasModelLoaded`s of 285-287 and the weapons' models, and
`GetRandomGangAmbientAnim`'s range is the inlined `rand() & 0xffff` form.

**Next:** with `__forceinline` on PlaceCouple for comparing only, the rest of the function: a stack slot more, PlayerPos.x
kept in ebp in the original, and the group loop's extra `PedInGroup < NumPedsInGroup` tests.
