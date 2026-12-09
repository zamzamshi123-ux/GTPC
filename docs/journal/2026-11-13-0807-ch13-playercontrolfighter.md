# 2026-11-13: CTaskSimplePlayerOnFoot::PlayerControlFighter matches (ch13)

**Done** (#264, Game/Task/TaskPlayer.cpp): `CTaskSimplePlayerOnFoot::PlayerControlFighter` (687530) matches. It was 6
bytes off: the break-fight distance's `MagnitudeSqr` summed x, z, y for the original's z, y, x.

**Learned:** opx's note had the mechanism (the squares' ranks come from C2's symbol numbers, which wrap at 16 bits, so
it's a count over the whole function). What moves the count naturally is the inline getters: each call's result is one
symbol, and a direct read of the member is none
(docs/symptoms/2026-11-13-0807-an-inline-getter-is-one-more-symbol-and-moves-a-sums-term-order.md). Measured with raw
reads first: the lock-on branch's eight `GetPlayerData()` swapped out, and no fewer, gave the original's bytes. The
natural form with a right count reads the ped's public members directly, `m_pEntLockOnTarget` (five) and
`m_pPedIntelligence` (two), and keeps `GetPlayerData()` for the protected `m_pPlayerData`; every one of the seven is
needed. With them, the three forms earlier passes had bent to keep the dot products right went back to Android's: the
2-player branch's `vecDesiredDirection` constructor, `DotProduct(vecDesiredDirection, GetForward())` in both branches
and `CVector2D vec2dStickVector(fStickX, fStickY)`.

**Decided:** no FAKEMATCH tag: a direct read of a public member is as natural as the getter, and an inline getter
leaves nothing in Android's binary either, so Android's source can't say which it was. The PR says so, for the
maintainer to judge. `m_pPlayerData` read directly (which needs a friend line in Ped.h) matched too at one point, and
wasn't needed here, so Ped.h is untouched.

**Next:** `CTaskSimpleSwim::ProcessControlInput` (688a90), in a pull request of its own as it needs that friend line:
its last difference after the structural fixes is the same kind of count (four fewer symbols ahead of the 2-player dot
products, which is its first four `GetPlayerData()`).
