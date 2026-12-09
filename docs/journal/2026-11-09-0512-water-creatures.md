# 2026-11-09: WaterCreature_c::Init and Update, WaterCreatureManager_c::Update

**Done:** the last three functions of `WaterCreatures.cpp` that are this file's (#286): `WaterCreatureManager_c::Update`
(`6e4f10`), `WaterCreature_c::Init` (`6e4160`) and `WaterCreature_c::Update` (`6e4670`), from Android's source. One FAKEMATCH
(#1188).

**Learned:** where PC differs from Android's text, as the asm shows it:

- `Manager::Update` sets `numToCreate = i` before handing the creature back to the pool, which lets cl share the
  `AddItem` call between the two arms.
- `Init` clamps with `MAX` (both sides evaluated in order) rather than `CMaths::Max`, does the rest under
  `if (m_pObject) { ...; return true; } return false;`, which puts the shared `xor al, al` after the success path, and
  clears `m_offsetPos` z first, then y and x, as `m_offsetPos.x = m_offsetPos.y = m_offsetPos.z = 0.0f` does.
- `Update` tests `randNum < 10.0f` before `changedDir`, has the player-distance arm first (`if (!m_processingCollision)`),
  tests `m_id` against 0, 1 and 2 one by one, multiplies `speed * (dist - 2.0f) * 1.1f` in that order, and needs its speed
  burst in parentheses (symptom of the same time).

**Decided:** from `sub_6E5200` on, the listed functions still don't look like this class, as the release on #286 said, so
they stay in asm.

**Next:** more chunks.
