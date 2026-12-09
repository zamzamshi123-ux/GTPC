# 2026-11-14: FireOneInstantHitRound in the original's locals (solo17)

**Done:** #2378. `FireOneInstantHitRound` (73af00) used Android's unused `CVector Temp` both for the hit ped's position
and for the bullet's path, to get one escaping variable. It now has the DWARF's locals: `Temp` declared at function
level and unused, `CVector vecTarget = pHitPed->GetPosition()` and `CVector2D vec2DPedDist(x, y)` in the ped block,
`koBaseAnim` (const 15, unused), and `CVector vBulletPath = *pEndCoors - *pStartCoors` with `fDotP` in the hit block
itself. It matches as it was, with no tag.

**Learned:** the last 20 bytes (vecTarget's y stored before its z is loaded, and InflictDamage's `push ecx` after its
vector's z store) came from the block vBulletPath is in, not from which variable the copy goes to: with Android's extra
braces round the path's code they differ, without them they match (docs/symptoms/2026-11-14-0331-*). The DWARF's lexical
blocks are worth checking against Android's braces wherever an escaping local is involved.

**Decided:** Android's source wraps vBulletPath's code in a block the original's DWARF doesn't have; noted in the pull
request for an Android issue.

**Next:** the same scan for the other matched functions (solo17's next pull request).
