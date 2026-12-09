# A constant range that starts after the declarations, with a line-0 row, is a statement, not initialisers

Family: locals

**Symptom:** locals our text and Android's never assign before use have a constant in libGTASA's location lists, but
the range doesn't start at the declarations. CFileLoader::LoadEntryExit (5b8030, FileLoader_overlay.cpp): posX, posY,
posZ, normX, normY and normZ are each `=0` from 0x46b354 to the end, after the other locals' initialiser stores and at a
line-0 row. Initialisers on their declarations (`float posX = 0.0f, ...`) give the same value from 8 bytes earlier
and no line-0 row.

**Try:** a statement after the declarations. dst (#3535) put three candidates through the splice test (vdep's
`var.py`): initialisers, `posX = posY = posZ = 0.0f; normX = normY = normZ = 0.0f;` and six separate stores. One chained
statement gives the six ranges and the line-0 row, and libGTASA has one more line than Android between `shutTime`
(2457) and `iNumVals` (2460), so it's one line. Same bytes:

```cpp
    int32 shutTime = 24;
    // dead stores, but the original has them: libGTASA's location lists give all six 0 from here on (an r15c
    // splice of this line into Android's file gives the same lists and the line-0 row)
    posX = posY = posZ = normX = normY = normZ = 0.0f;
```

The ranges place stores in branches too. CPlaceName::Process (571f20, user.cpp): the DWARF's `bNewZone` (line 72) is
`=0` from the zone test's compare to the end of the else, then `=1` to the end; `bNewZone = FALSE;` before the test and
`bNewZone = TRUE;` last in the else give both ranges exactly (0x50 and 0x1e bytes), `FALSE` first in the if arm
doesn't. A range that starts at the declaration is the plain initialiser, as
[11-15-1519](2026-11-15-1519-what-libgtasas-location-lists-settle-and-what-they-dont.md) says (dst landed
`float fAlpha = 11.0f;` in CPostEffects::Fog and `float fDropRandom = 0.2f;` in RenderRainStreaks that way, the range
lengths 0x39c and 0x35c), and a const_value only says the value never changed, so its plain spelling is an
initialiser (`UInt16 loop = 0;` in AddCounter and AddCounterCounter, `bool fail = false, rt;` in streaming.cpp).

Not every list is reproducible: CAEPedAudioEntity::HandleFootstepEvent's `bLoadNewBank` has six pairs, an empty `=0`
then `=1` at each surface's not-loaded branch, and neither `FALSE` ahead of the chain with `TRUE` in each branch (2
ranges) nor both stores in each branch (const 1) gives it. In all eleven functions dst landed, cl 13's code didn't
change, and the new declarations (bNewZone, fAlpha, fDropRandom, the two `fail`s) moved no function in their units;
where a dead store is one symbol off a count-fragile form it can decide one (ReportCollision's `bBottomedOut`,
[11-20-0048](2026-11-20-0048-a-dead-store-in-a-location-list-is-a-symbol-cl-counts.md)).

A range that starts at the first instruction after a call is the same case without the line-0 row. CWeapon's
DoTankDoomAiming and DoDriveByAutoAiming have `BestDist` constant from +0x8a and +0xc8, after FindObjectsInRange and the
`nNum` sum. The assignment there gives those offsets, and Android's initialiser gives +0x16 and +0x22, so two #3818 tags
became plain notes (aud32, #3932). CVehicle::DoTailLightEffect's `colR` starts right after an inlined Sqrt, and rck
(#3935) took that tag off the same way
([11-23-1015](2026-11-23-1015-declare-locals-in-the-order-and-place-libgtasas-decl-lines-and-scopes-show-not-in-the-die-order-of-a-one-line-declaration.md)).
