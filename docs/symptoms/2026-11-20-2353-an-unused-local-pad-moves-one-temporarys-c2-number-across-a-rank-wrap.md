# An unused-local pad moves one temporary's C2 number across a rank wrap

Family: locals

**Symptom:** a class L pad (a run of unused locals kept only for cl's numbering, #3296's grading) holds one operand order
in one statement, and no other count does. The logging compiler (`tools/logging-cl.py`, `commute` lines) shows what the
pad really moves. It isn't the locals' total. It is the number of one temporary, which C2 hands out from pools, so the
number jumps rather than counting up, and the operand rank built from that number wraps at 65536. crK measured each pad
with and without it (scratch copies, the build's flags and PCH, the function's listing compared with frame offsets
resolved). The ranks read off the `commute` lines:
- a square inside a sum (`(mul x x)`, Magnitude/Magnitude2D of a split vector) ranks 96n+48 mod 65536, so it wraps at
  n = 683, 1365, 2048;
- a split member as an `add` operand ranks 32n mod 65536 (wraps at 2048, 4096);
- a `tv` value number ranks (n mod 1024)*64.

The larger rank goes first. Per pad:
- **#2101** DoTrainGenerationAndRemoval (lines 1785, 1806 of train.cpp): the x member of each Magnitude2D vector must
  be at most 682 (or above its y). With 0, 4, 12, 20, 24, 25 and 32 pads, line 1785's x member is 606, 706, 682, 658,
  662, 663, 638, and line 1806's is 711, 715, 691, 667, 671, 768, 743. Only 20-24 put both under the wrap.
- **#2351** ProcessCommands1200To1299 (case 1289, `vecDiff2D.Magnitude()`): without the pad x is 1357 and y 1415. The
  8 pads put x at exactly 1365, the first number past the wrap, so y's square goes first, as in the original.
- **#2345** CBike::ProcessControl (line 1710, `vecCOM + GetMatrix().GetRight()`): vecCOM.x is 4054 with the pad and
  4142 without it. Past 4096 its rank wraps below the GetRight temporary's.
- **#2671** CreateRoadsignAtomicA (the RwV3dAdd of `trans`): with the 39 floats, tv1190 ranks above trans.x's member 278.
  Without them it is tv1094 against 239, and trans goes first.
- **#3014** PickNextNodeRandomly (line 5899, the long-link test's GetCoors().y): its $T is 1360 with the pad and 1387
  without it.
- **#2104** PickNextNodeToFollowPath: the listing differs only in frame slots and registers at line 4509 (one commute
  line differs).
- **#1153** ApplyCollision(CEntity*): no commute decision differs. The ped arm's DotProduct load order comes from a later
  pass, not traced here.

**Try:** no DWARF-backed declarations give these shifts. The DWARF lists no local the text lacks in any of these
functions (crA). crK rechecked train.cpp's, script7.cpp's case 1289, KillPedWithCar, CHeli::ProcessControl and
ApplyCollision(CEntity*): scopes and inlined records agree too. In script7.cpp's case 1289, libGTASA's rows leave
code-free lines between the stores (2195-2197 and 2203-2206, and in the 3D case 2223-2226 and 2234-2237), but no DWARF
local or inlined record sits in them. An unused local or a static moves C1's serial (crB, crJ),
and a dead constant store numbers nothing (crF), so none of them reaches these per-function pools. Paying a pad with
backed code means finding a real statement that hands out about as many C2 numbers ahead of the temporary, or one that
changes the operand. The second is how #2518's SteerAIHeliTowardsTargetCoors pad goes
(2026-11-20-2353-a-member-loads-column-shows-which-pointer-it-was-read-through). Measure first with the logging
compiler: the numbers needed (for example x at most 682 at two lines) tell you whether a candidate could work at all,
before anything is tried in the tree. Kit: ~/.cache/gtasa-pc/research/crK/bin/pv.py, cdiff.py, cdall.py.
