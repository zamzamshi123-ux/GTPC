# A member load's column shows which pointer it was read through

Family: locals

**Symptom:** a function casts its parameter to a local (`CHeli *pHeli = (CHeli *)pVeh;`). Android's text reads the
members through the parameter, and an unused local is needed to fix an operand order. In
CCarCtrl::SteerAIHeliTowardsTargetCoors (carctrl.cpp, #2518), without `Int32 nUnused` the distance's x term subtracts
its two `GetPosition().x` the other way round.

**Try:** read the member loads' columns in libGTASA's rows (`tools/lines.py ... --cols`). A load's column is where the
member name starts, so a base pointer one character longer moves every column by one. In SteerAIHeliTowardsTargetCoors
all of them fit `pHeli->`, never `pVeh->`:
- `if (pHeli->HeliRequestedOrientation` puts the load at 11349:13;
- the TargetCoors copy is at 11351:78;
- `pHeli->AutoPilot.TargetCoors.x` is at 11356:78, and `pHeli->GetPosition().x` at 103;
- in the distance, 11357:64/89 and 11358:43/68.

So the original read every member through pHeli. With `pHeli->` throughout and the pad removed, the logging compiler gives
the matched function's listing exactly (82 instructions, frame offsets resolved; scratch compile on 1ce02db95). With the
pad kept, the listing is the same too. Reads through a named local rank by that local's number, not the parameter's, and
that turns the commute the pad was there for. It isn't in the tree yet, because carctrl.cpp was under a live claim. Look
for the same thing wherever a pad or a probe sits in a function with such a cast: the columns decide which pointer each
statement uses.

**The shift adds up along the line (ptr, #3650):** each respelled pointer moves every later column on the line by
len(alias) - len(pointer), so a line with two reads through the alias shifts by one step, then two. In
CEventHandler::ComputeDamageResponse (4c0170) libGTASA's row 3882 has the two `GetSourceEntity()` calls at columns 21
and 56, where the text through `pEvent->` puts them at 15 and 44: +6, then +12, `pEventDamage` (the DWARF's cast local,
3575) against `pEvent`:

```cpp
            if (pEventDamage->GetSourceEntity() && pEventDamage->GetSourceEntity()->GetIsTypePed())
```

A shift that stays the same along a line, or doesn't grow with each read, is spacing or wrapping, not a pointer. ptr
found nothing column-backed in the tagged FlyingControl, ApplyCollision, SetupPaths, AddToPopulation and
DoBulletImpact that way. carctrl.cpp's heli and plane steering (ten functions, after #3640 landed 42a630) read
`GetPosition()` through `pHeli`/`pPlane` on every FlightDirection line and most AutoPilot target fields too, while
the mission and state lines (`bLeaveAfterAWhile`, `Mission`, `m_nHealth`) read through `pVeh`. Every swap the columns
backed gave the same bytes, so the columns, not the code, decide it.
