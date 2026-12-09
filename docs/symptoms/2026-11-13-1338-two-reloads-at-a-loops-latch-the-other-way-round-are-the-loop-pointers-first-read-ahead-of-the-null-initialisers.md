# Two reloads at a loop's latch the other way round: the list pointer was read ahead of the NULL initialisers

Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.

Family: locals

**Symptom:** an inner loop's latch reloads two values that were spilled round the loop's body, `mov esi, [pBike] / mov
edi, [this]`, where the original has the same two instructions the other way round, and nothing else in the function
differs. The scheduler's log has the two loads as tied nodes (same priority and height), issued in the order they
came in, so it isn't the scheduler. In the allocator's log the two values' live ranges are taken off in the same
order, with the same priorities and registers, in both forms: what differs is only a range's id. `CPed::
MakeTyresMuddySectorList` (6ae0d0): with Android's `CBike *pBike = NULL;` at the declarations and `for (pNode =
list.GetHeadPtr(); pNode;)` after them, pBike's two ranges are ids 39 and 40, below `this`'s (42 to 46), and pBike is
reloaded first. The prologue is the same in every form below.

**Try:** move the outer loop's first read ahead of the initialisers: `CPtrNode *pNode = list.GetHeadPtr();` at its
declaration, then `CAutomobile *pCar = NULL; CBike *pBike = NULL;`, and `while (pNode)`. pBike's second range (the one
at priority 0, with only `esi` free) is then id 84, above `this`'s, and the latch reloads `this` first, as the
original does: the function went from 8 bytes off to 4, and matched with its other difference fixed. The two NULLs
as statements after `pNode = list.GetHeadPtr();` give the same id and the same latch, and inside the `for`'s first
clause the same id (its bytes weren't compared); pCar and pBike both left uninitialised give id 84 and the latch too,
with another prologue. Not moving the id or the latch: pBike declared ahead of pCar, `pBike = (CBike *)pCar;` for the
second NULL (id only), either arm's two assignments the other way round, the player test or the mass test with its
operands swapped, a `continue` for the wheel test. So when a latch's reloads are swapped, compile a form with the
variables left uninitialised: if that flips them, look at what the function's first statements do ahead of their
first assignment.
