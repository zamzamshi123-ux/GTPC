# An inlined operator on the declaration line can replace direct member reads that stood in for a count

Family: calls

**Symptom:** a count-chosen form of getters (some reads written as direct member reads where Android and the DWARF have
the getter) is the only exact one, and it's the reads ahead of one order-sensitive statement that have to be direct.
`CTaskSimpleSwim::ProcessControlInput` (688a90) matched only with no GetPlayerData() among its first four reads (one,
two, three or four getters there: 13, 25, 12 and 13 bytes off, the 2-player dot product's sum order); the ten reads
after it were free.

**Try:** look in the DWARF for an inlined call ahead of the sensitive point that our text writes another way. libGTASA
inlines `_ZdvRK9CVector2Df` (`operator/(const CVector2D &, float)`) at 1944, the stick vector's declaration line, which
is Android's `CVector2D(...) / 128.0f`; ours had `vec2DStickVector /= 128.0f;` on a line of its own. With Android's
operator copies in the file (as TaskJumpFall.cpp and WaterLevel.cpp have them) and that form, all fourteen reads take
the getter and it's exact, as are the DWARF-only getter sites (gpd, #2193). The same check found nothing for
PlayerControlFighter (687530), whose `/=` is the DWARF's own (`_ZN9CVector2DdVEf` at 1044).
