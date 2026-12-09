# A precompiled copy's place in the original bounds its .pch offset by the unit's records around it, and no list meets every unit's bounds

Family: tools

**Symptom:** a copy of a precompiled inline comes out at another place among a unit's copies than the original's
(cpo's "precompiled copies merged at another place", 101 + 37 on #3750), and you want to know where the original's
precompiled.h had its header.

**Try:** turn each such copy into bounds on its `.pch` offset, then intersect them across units.
- **How the places come about.** A unit's copies are its own `ex` records (the header inlines it parses itself) and the
  `.pch`'s records merged by offset ([11-25-1428](2026-11-25-1428-a-precompiled-inline-holds-its-caller-when-its-offset-in-the-creators-il-is-past-the-callers-offset-in-the-units.md)).
  IplStore.obj's first 45 copies are exactly that: ex 0x61f, 0xad9, then `.pch` 0x30ff, 0x3348, 0x4c43, then ex 0x4d6d,
  and so on. Over the game, 3,365 of the 4,630 copies that have a record (72.7%) come out in offset order. The rest are
  held: templates, vtable groups, late inlines.
- **Bounds.** Take the unit's own records whose offsets increase in the original's order (the in-order skeleton). A
  precompiled copy between two of them in the original had its `.pch` offset between theirs. pchc's `kit/bounds.py`
  does this with our `ex` offsets (`kit/gatherall.py`: every unit's records and the `.pch`'s, named from the unit's
  own `gl`).
- **On main 631c4d8fc**, 330 precompiled copies in 353 units:
  - 87 fit our offsets.
  - 128 want the `.pch` record earlier than ours, or a longer unit IL ahead of them: AESoundManager.h 28 (median gap
    0x715), Quaternion.h 15, Vector.h 13, Rect.h 12, Vector2D.h 10, AnimBlendHierarchy.h 9, CompressedFloat.h 8.
  - 115 want it later. 68 of those sit past the whole `.pch` (their lower bound is above 0xe600), so they're late
    copies, not offsets. Of the rest, Streaming.h wants later 19 times against 2 earlier (IplStore needs it above
    0x894b and streaming above 0x9d93; ours is 0x58cb-0x67e0), and Timer.h 9 times against none (above 0x2c67 in
    Entity, 0x57aa in streaming, 0x5d9d in script and 0x8bf5 in carctrl; ours is first, 0x454-0xbac).
- **No list meets them all.** The bounds' intersection is empty for most headers:
  - Clock.h has to be below 0x2078 in gamelogic and above 0x69bb in TimeCycle.
  - carctrl's run wants Maths.h's, Vector.h's, Vector2D.h's and matrix.h's copies ahead of a record at `ex` 0x72. A
    `.pch` record never starts below 0x438, so its unit had more IL of its own ahead of that record than ours does.

  So the copies point the same way as pco's fit ([11-26-1438](2026-11-26-1438-the-originals-precompiled-inline-copies-fit-one-pch-order-but-ours-cant-take-all-of-it-because-our-units-il-is-shorter.md)):
  Timer.h and Streaming.h later, the maths and animation headers earlier. But the units' own IL ahead of the copies
  differs from the original's in both directions. A list change can move them only where a unit's IL matches, and it
  makes other functions wait (pch5, pco's T1). Find the unit's missing or extra IL first (its includes, its header
  bodies), and only then the list.

Kit (backed up to ~/.cache/gtasa-maintainer/pchc/): `kit/gatherall.py OUT.json [SOURCE...]` (about 3 minutes for the
game), `kit/bounds.py GATHER SEQ2 OUT` (SEQ2 from the maintainer's cpo kit `seq2.py`), and `kit/modelcheck.py`.
