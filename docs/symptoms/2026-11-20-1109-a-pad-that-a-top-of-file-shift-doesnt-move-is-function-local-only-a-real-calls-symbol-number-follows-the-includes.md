# A pad that a top-of-file shift doesn't move is function-local; only a real call's symbol number follows the includes

Family: locals

**Symptom:** a squared distance's x term loads its two factors the other way round, or swaps their stack slots, and an
unused local or a dead block fixes it. The real precompiled header (#3573) moved every unit's symbol numbers by
thousands, and it looks as if the original's include order might do the pad's job.

**Try:** remove the pad, then force-include `extern int` pads at the top of the file (250 to 32000; one `#include` of a
generated header in the test copy) and see whether the plain form's bytes move at all.
- **If they don't move,** the order follows the function's own C2 numbering, and no header or include order can stand
  in for the pad. fmpch saw this in seven: 457410 (#3091), 5f0360, 53fa70 and 42a630 (#2518), 427740 (#2104), 42de80
  (#3014) and 436540 (#2730). Their callees are inlines (GetPosition, GetCoors, FindNodePointer). The same goes for
  crF's D-P probes (#3538).
- **If the bytes change with the shift,** look for a real call in the distance, like FindPlayerCoors. The commute rank
  adds the callee's symbol number (docs/symptoms/2026-11-20-0833-*). Then move the existing `#include` that declares it.
  - In `CCarCtrl::GetAIHeliToAttackPlayer` (42f3c0, #1328), player.h right after carctrl.h puts FindPlayerCoors at
    15011, down from 22030 after World.h, and Android's text matches with no pad.
  - It also matches at 13765 (player.h first in the file) and up to about +900 above 15011.
