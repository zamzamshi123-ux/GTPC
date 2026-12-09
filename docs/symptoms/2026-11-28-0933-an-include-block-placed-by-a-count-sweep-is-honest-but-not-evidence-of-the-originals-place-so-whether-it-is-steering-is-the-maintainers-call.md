# An include block placed by a count sweep is honest, but it isn't evidence of the original's place, so whether it's steering is the maintainer's call

Family: locals

**Symptom:** a backed change (here a body moved to its .cpp) breaks a count-fragile function in a unit the change
doesn't touch, and a sweep of include positions finds one that keeps the window. The new lines are real includes in
a plain order, so they look like any other include move. But no copy of the original's put them there. #4314 (evh5)
is the case
([the chain file](2026-11-28-0933-a-header-that-includes-another-only-for-an-in-class-body-puts-that-headers-copies-ahead-in-every-reader-so-moving-the-body-to-its-cpp-breaks-the-chain-and-places-the-copies.md)).
CPedAttractor's in-class operator bodies used to instantiate `CPool<CPedAttractor>`'s ~29 member symbols in
PedGroup.cpp ahead of TaskBasic.h. Without them, CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks (5f8180)
needed +26..+31 (evh5's 64-shift sweep). With main's PedGroup.cpp on the merged headers, try-func gives 5f8180
`DIFFERS` (1 failed; aud124's `pg-nopay.log`).

evh5's serial sweeps (scratch `fm/evh5/kit/pgsweep.py`, `pgsweep2.py`, `pgvar.py`) found what keeps the window:

- Pools.h plus one of World.h, TaskCar.h or TaskCarAccessories.h, ahead of TaskBasic.h;
- taskallocator.h there too, but PedGroup.obj's model goes 2 → 4;
- TaskBasic.h right after Events.h or PedIntelligence.h, but the model goes 2 → 6.

Pools.h alone after TaskBasic.h, which is Android's place, fails in every combination tried. #4314 landed World.h,
since Android's file also has it ahead of TaskBasic.h (PedGroup.cpp:19-30 on main):

```cpp
#include "PedGroup.h"
// World.h, fxSystem.h, Pools.h and TaskBasic.h right after PedGroup.h, in Android's order of the four, where Android's
// file has them after Camera.h, population.h, ModelIndices.h and taskallocator.h: ...
// PedGroup.obj has no copies from World.h or Pools.h, so their place doesn't move one
#include "../Core/World.h"
#include "../Effects/fxSystem.h"
#include "../Core/Pools.h"
#include "../Task/TaskBasic.h"
```

**What it is** (aud124's strict audit, #3750
[7235962022](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7235962022)): count steering, done
honestly.

- **It isn't Android's list.** Android's PedGroup.cpp has World.h at :21 (after Camera.h), fxSystem.h at :26, Pools.h
  at :31 (after ModelIndices.h) and TaskBasic.h at :40 (after taskallocator.h). Only the four's order relative to each
  other is Android's. Inversions against Android's list are 94 on main and 94 after, as World.h's drop from 14 to 5
  and Pools.h's rise from 5 to 13 cancel out (aud124's `inv.py`).
- **The original's copies say nothing either way.** PedGroup.obj's 198 rows in config/matched have no copy from
  World.h or Pools.h, and none of its copies moves (seq3, pairreg).
- **It's honest.** It adds no symbol and invents nothing. It moves four real includes, so it's not a pad or an
  anchor, and the comment says what chose the place. But it isn't "paid with real declarations" in the 2026-11-19
  ruling's sense
  ([11-19-2311](2026-11-19-2311-a-count-payment-is-a-declaration-libgtasas-dwarf-has-and-no-libgtasa-unit-defines.md))
  either. It pays with declaration order.
- **It has precedent.** PedGroup.cpp's earlier include moves for 5f8180 are the same kind: VisibilityPlugins.h after
  TaskBasic.h in #4063 (inl), TaskBasic.h in #4076 (c51) and fxSystem.h in #4131 (hdr), each found by a sweep. aud43
  judged the first readable, as "an include order is a declaration order"
  ([11-24-0731](2026-11-24-0731-an-inline-defined-after-its-class-costs-3-where-an-in-class-body-costs-2-and-an-include-move-pays-a-header-change-only-where-the-fragile-units-key-is-a-header-symbol.md)),
  and they were merged untagged. By that precedent this block needs no tag either.

**Try:** until the maintainer rules, keep the two kinds of include line apart.

- **Backed:** a line placed by the unit's own copies, with the addresses in its comment. For example, #4315's
  PedIntelligence.cpp lines
  ([the precompiled-copy file](2026-11-28-0933-a-precompiled-copy-written-at-its-first-users-place-backs-the-include-that-brings-that-user-and-cwprobe-maps-identical-at-all-64-shifts-show-no-hidden-payment.md)).
- **Count-chosen:** say so in the comment, as #4314's does, and give the inversions against Android's list in the PR.
  Report it as a payment, not as evidence.

The question is open on #3296 (sum10's addendum,
[7236231094](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7236231094), B1): are count-chosen
include positions readable include order, or steering? If they're steering, #4314's block and the moves of #4063,
#4076 and #4131 fall together. 5f8180 then has no backed payment, and the operator move
would have to wait or be tagged. A hold-steering form choice is the same kind of question
([the hold file](2026-11-28-0933-a-same-bytes-form-that-only-moves-a-hold-is-a-steering-choice-not-the-case-where-pcs-bytes-accept-only-one-form.md)).
