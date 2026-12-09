# 2026-11-17: CPickup::Update's 370 and weapon-block tests (dec14)

**Done:** CPickup::Update (457410) is unchanged at 281 (147 with registers and stack masked). This is notes only.

**Seen:** the logging cl shows the race pk found. tv2048's first piece (prio 103, with only ebx free) is coloured before
`this` (prio 127, with edi and ebp free, preferring ebx). In the weapon part, the original keeps pPlayerPed in no
register: it reloads it from its home at 457a69 and 457afb. `this` is in esi from 4579c2, 370 is in ebx, and tv2048 is
rebuilt from this's slot at 457a8c. Ours has pPlayerPed in ebx from 457981 and spills tv2048 to [esp+1ch].

**Tried:** these were all equal or worse:
- the 370 test as an `else if` of the bDoPreRender test, or joined to it with `||` (both 283/149);
- the 370 test nested under `if (GetPadFromPlayer())` (281);
- the weapon block's `if (bPickedUp)` as an `else if` after the 370 test (281), and with both tests chained (283);
- `bPickedUp == true` at the weapon block (318/179);
- the Type chain written as `!(== || ...)`, or with `bPickedUp &&` in front (both 281);
- `== true` on the bribe arm's IsSphereTouchingVehicle (283);
- `!= NULL` on GetTaskJetPack and GetPadFromPlayer, and `== true` on IsDisabled and bDoPreRender (all 281).

**Next:** the same requirement as #3064's notes. pPlayerPed's and tv2048's pieces need to end at the 370 test, so that
370 can take ebx through the weapon block.
