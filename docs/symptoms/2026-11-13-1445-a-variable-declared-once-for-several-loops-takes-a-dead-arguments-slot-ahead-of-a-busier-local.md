# A loop variable declared once for several loops takes a dead argument's slot ahead of a busier local

Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.

Family: locals

**Symptom:** every instruction is the original's but two locals have each other's stack slot, both of them dead
arguments' slots, and with slot offsets and loop padding masked a sequence diff shows nothing but padding.
`CWorld::ProcessLineOfSight` (56ba00): the original keeps `fRatio` in `refEntityPtr`'s slot and the tile loops'
variables in `vecStart`'s; the draft had them the other way round (187 differing instructions, 14 masked, all `lea
esp, [esp]` and the like).

**Try:** count references per declared variable in the frame log (`tools/frame-model.py log`, then `show`). Locals
are offered the dead arguments' slots in the list's order, most referred to first, and the first dead slot goes to
the first local that can have it. The draft declared one `LoopYTile` for each arm of the diagonal walk, shared by its
six loops: 24 references, ahead of `fRatio`'s 21, so it took `refEntityPtr`'s slot and `fRatio` the next one.
Declared in each `for` (`for (int32 LoopYTile = CurrentYTile; ...)`, which is Android's text and what the matched
sibling `GetIsLineOfSightClear` has), each has 4, `fRatio` is first in the list and takes that slot, and the function
matches. So when a local sits in the argument slot the original gives another, look for a variable that several loops
or blocks share and give each its own declaration (or the reverse, when the original's has the first slot).
The one shared declaration was put there earlier because it made the function's first 0x27c bytes match while the
`if`s over the loops were still spelled wrong: a frame lever pulled before the control flow is right can hide the
right form.
