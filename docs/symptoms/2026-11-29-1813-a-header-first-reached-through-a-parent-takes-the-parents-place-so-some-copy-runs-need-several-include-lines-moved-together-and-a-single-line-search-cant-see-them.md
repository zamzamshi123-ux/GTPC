# A header first reached through a parent takes the parent's place, so some copy runs need several include lines moved together, and a single-line search can't see them

Family: calls

**Symptom:** a unit's copies are out of the original's order in a way that looks like include order, but no single
include line moved or inserted fixes it: pred4's search of every single move
([the include-move predictor](2026-11-29-1046-libclang-tags-each-il-body-with-its-include-piece-so-the-predictor-searches-include-moves-and-finds-8-copies-only-ones-in-25234.md))
and wp4's single-line sweep (#3751 [7249447345](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7249447345))
found nothing more for carctrl, which still had 5 copies out (1,251 image bytes). Each line tried alone either changes
nothing or puts another copy out.

**Try:** read the run as a chain of first parse places and move the lines together (mrg, #4372, merged 17:12Z; #3750
[7259413972](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7259413972); zsrv's scratch
`fm/mrg/s/carctrl`). carctrl is on the empty `.pch` (#4346), so every copy is an own body at its header's first parse
place, and:

- **M2.** A header first reached through a parent takes the parent's place, and the parent brings its other children
  in around it. So a run "A's copies, then B's", where B's first reader also brings in something that has to come
  after, needs a line for B's predecessor A as well. Each fix is a pair or a chain of lines.

carctrl's steps, each a scratch compile with the real flags (copies out):

| variant | out |
|-|-|
| main 40e36f73d | 5 |
| Debug.h first | 5 (DebugLog lands ahead of math.h's asinf) |
| `<math.h>`, Debug.h first | 4 |
| + TaskTimer.h ahead of Events.h | 4 (TaskTimer's copies land ahead of Events.h's Vehicle.h ones) |
| + Vehicle.h, TaskTimer.h ahead of Events.h | 2 |
| + Vector2D.h, matrix.h, ColModel.h ahead of player.h | **0** (landed) |
| the same without Vector2D.h | 2 (CVector2D's copies after GetUp) |
| the same without matrix.h | 1 |

The landed list is src/Game/Control/carctrl.cpp:1-14 (`<math.h>`, Debug.h, Vector2D.h, matrix.h, ColModel.h, player.h)
and :46-52 (Vehicle.h, TaskTimer.h ahead of Events.h), each with the addresses in a comment. #1328's "player.h first"
(FindPlayerCoors's symbol number in GetAIHeliToAttackPlayer, 42f3c0) no longer binds: carctrl.obj is the same in all
335 sections, only the `$L`/`$T` unwind labels renumber, and 42f3c0 matches at every shift from -32 to +31. Gates:
copies 5 → 0, image 41,919 → 40,161 on its base (-1,758), seq3 165 → 160, strict byte-exact 18,586 → 18,670, 0
SUSPECT, pairreg 4 fixed and 0 regressed, cwprobe `--full` the same as main's.

**Each line graded** (aud141's strict audit of the merged squash 243b43836 against its parent, #3750
[7260110123](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7260110123), PASS; scratch
`fm/aud141/s/carctrl/x1..x8`, each dropping or reverting one line, base 5, head 0):

| line | the original's own copies of that header there (objdump of the compact exe) | without it |
|-|-|-|
| `<math.h>` | asinf, atanf, atan2f at 4207a0/b0/c0 (`fld`+`call asin`+`ret`, `fld`/`fld1`/`fpatan`, `fld`/`fld`/`fpatan`): math.h's own inlines, deps/vc7's MATH.H:435-440, not CMaths::ATan/ATan2 (4207e0/f0, same bytes, but Maths.h's Max at 420800 follows DebugLog) | 1 (x1) |
| Debug.h, moved | CDebug::DebugLog (`ret`) at 4207d0 | 1 (x2) |
| Vector2D.h, new | CVector2D(float, float) and Magnitude at 420840/860, and through its chain Maths.h's ATan/ATan2/Max and Vector.h's `operator-` (4207e0-420820) | 2 (x3) |
| matrix.h, new | CMatrix::GetUp (`lea eax,[ecx+20h]`) at 420880 | 1 (x4) |
| ColModel.h, moved ahead of player.h | GetBoundBoxMin/Max at 420890/8a0 | 1 (x5) |
| player.h, moved | GetLastTargetVehicle at 4208b0, then pathfind's run | 2 (x8, player.h first again) |
| Vehicle.h, moved | SetIsHandbrakeOn, GetSteerAngle, SetGasPedal, SetBrakePedal at 420dc0-420e00 | 2 (x6) |
| TaskTimer.h, new | CTaskTimer::Set/IsOutOfTime at 420e10/420e30, ahead of Events.h's 420e60 | 2 (x7) |

Every line has copies of its own at its place, so all eight are copies-only (12:43Z) and none is IL-only (#4331), and
every line is needed. That's the check of
[the copies-only file](2026-11-28-1901-an-include-line-is-copies-only-when-the-originals-run-has-that-headers-own-copies-there-and-il-only-when-it-is-there-for-byte-room.md),
done line by line.

**Why the single-line searches missed it.** A single move can only put one header's first parse place earlier. Where
the header comes in through a parent, the parent's other children come with it, so the run is right only when the
lines around it move too. pred4's model sees the pairs once it's asked for them: mrg's `fm/mrg/kit/pair4.py` inserts
"A, B" at every place for each dropped copy and its original predecessor's header, tree-wide. That's 202 candidates
and 2 hits besides carctrl: taskallocator's PedGroup.h + taskallocator.h (d 1; wp4b dropped that line for +13 image
bytes, [the fit file](2026-11-29-1046-a-copies-only-include-line-can-fit-short-of-exact-or-cost-image-bytes-through-the-rdata-section-order.md))
and TaskCar's Vehicle.h + Route.h (d 2, own 3 → 1; TaskCar's `.bss` changed under wp4's line). Most dropped copies'
predecessors are precompiled, which no `.cpp` line moves.
