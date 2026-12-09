# A commutative load order follows the memory accesses ahead of an operand's first use

Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.

Family: floats

**Symptom:** `fld a / fadd b` where the original has `fld b / fadd a` (or a product's two inlined copies paired the other
way round), both operands memory, and no order of the terms in the source changes it. Drafts left for this include
`CCheckpoints::Update` (7229c0), `CMenuManager::AdditionalOptionInput` (5773d0), `CHud::DrawPlayerInfo` (58eaf0),
`CWeapon::FireInstantHitFromCar` (73ec40) and `CAutomobile::ProcessSwingingDoor` (6a9d70). ProcessSwingingDoor
matched once `orien`'s initialiser was written as three assignments, ahead of the dot product (FAKEMATCH #1640).

**Seen**, in test files compiled with cl 13 at `/O2`, with `struct S { float a, b, c, d; }` and `o[0] = p->a + p->b;` at
the end of a function:

- With nothing ahead of it the load order is `b` first, and `p->b + p->a` gives the same: the source order is dropped.
- Statements ahead of it change the order only when they come before the first use of `p->b` in the function: k
  statements `o[j] = q->x[j];` ahead of `o[1] = p->b; o[2] = p->a;` give `a a b b a a b b ...` for k = 0, 1, 2, ...;
  the same statements put between `o[1] = p->b` and `o[2] = p->a` change nothing, and put between `o[1] = p->a` and
  `o[2] = p->b` they flip it again with the same period. Which operand's first use counts isn't the source's left or
  right one, nor the higher offset (for `b` and `c` it was `b`'s, for `a` and `c` it was `c`'s).
- A store-only statement (`o[j] = 0.0f;`) flips it every statement (`a b a b ...`), an inlined getter
  (`o[j] = q->Get(j);`) or a named temporary (`{ float t = q->x[j]; o[j] = t; }`) also every statement, where the direct
  copy flips it every second one. A reference (`float &r = q->x[j]`) or a cast counts as the direct copy.
- Dead locals (`float t = 1.0f;`, `int i = q->n[j];` never used), up to 69 `struct Dn;` declarations
  ahead of the file and up to 23 other functions ahead of it in the file change nothing.

**Seen in game code:** `CBoat::AddWakePoint` (6f2550) pairs its distance's two `GetPosition().x` copies the other way
round with Android's `uint8 boatSpeed = m_vecMoveSpeed.Magnitude() * 100.0f;` and the original's way with
`float fSpeed = m_vecMoveSpeed.Magnitude() * 100.0f; uint8 boatSpeed = fSpeed;`, the same instructions otherwise: a named
temporary ahead of the first `GetPosition()`. That's a FAKEMATCH (#1590). In `CCheckpoints::Update` all 27 mixes of
`+=`, `x = x + m` and `x = m + x` for the three components gave the same code, as expected from the above: the
statements that count are the ones before `m_multiSize` and `m_pointDir.z` are first used.

**Try:** look at what comes before the first use of the two operands, not at the expression itself: an accessor where
the source reads a field directly (or the reverse), or a named temporary where it nests an expression, shifts the count.
Without a reason from the asm for which one the original had, it's a FAKEMATCH.
