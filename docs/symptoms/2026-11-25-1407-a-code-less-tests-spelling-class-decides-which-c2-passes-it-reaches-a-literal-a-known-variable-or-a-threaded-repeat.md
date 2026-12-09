# A code-less test's spelling class decides which C2 passes it reaches: a literal, a known variable or a threaded repeat

Family: flow

**Symptom:** a function matches only with a test that leaves no code: an always-true `if (1)`, a dead
`bool bDebug = false; if (bDebug) { ... }` block, a repeated null test, a self-compare. Under the 2026-11-24 ruling
it's steering and stays tagged ([CONTRIBUTING.md](../../CONTRIBUTING.md)), and paying it needs live code that gives C2
the same event and adds no instruction. Which event that is depends on when C2 drops the test, and that depends on
how the condition is spelled, not on what it means.

**Try:** sort the test into one of three classes and read off what it can change (cfa, 2026-11-25, cl 13 with the
logging C2, no PR; scratch tests `~/.cache/gtasa-pc/fm/cfa/t/l1.cpp` to `l7.cpp`, validated on six tagged functions):

| Class | Spellings | Inliner frequency | Locals numbering | Layout (RPO) | Late temporaries | Register priority |
|---|---|---|---|---|---|---|
| L, a literal or C1 constant | `if (1)`, `if (0)`, `true`/`false`, a `const bool` local, a `static const`, a const global, an enumerator, `sizeof(...) == n`, `x \|\| 1` | counts | counts | none | none | none |
| V, a variable with a known value | `bool b = true; if (b)`, `int t = 0; if (t == 0)`, `if (!t)` with t false, self-compares `x == x`, unsigned `u >= 0` | counts | counts (the flag takes a number too) | counts | counts | none |
| T, a test the optimiser knows on the path | a repeated null test, `if (bUseNodes)` inside `else if (bUseNodes)` | counts | counts | the threaded edge only | not measured | none |

- **Inliner frequency.** The block frequencies come from the raw IL, so every class is a 50/50 split
  ([11-24-1445](2026-11-24-1445-cl-13s-inline-verdict-is-a-frequency-threshold-a-callee-of-early-e-stays-out-of-line-at-a-site-of-frequency-f-when-e-is-at-least-518-over-6-plus-1-over-f.md)).
  In l2.cpp every class-L wrapper moves an inner call's site from 0.25 to 0.125 (weighted 74 to 104); `gA || 1` is
  two tests (0.1875).
- **Locals numbering.** C2 numbers parameters, locals, `$T` temporaries and split members at their first reference in
  the IL, before anything folds. So a dead block's reads, even under `if (0)`, give those members their numbers early.
  In l3.cpp `Cam.y`/`.z` are `$8`/`$10` under `if (0)`, `if (false)` and `sizeof`, `$9`/`$11` under a `const bool k` or
  a `bool d` (the flag takes a number), and `$27`/`$29` with no block.
- **Layout.** Class L is gone before the reverse-postorder relink (`10735cd3`). Every class-L wrapper in l2.cpp has the
  same `order regs` and the same bytes as `if (1)`. A class-V test survives the relink: its jcc's target side is walked
  first and reorders the blocks, and the test is folded only before register allocation. So branch inversion, the
  late layout pass and cross-jumping all run on the reordered list. A class-T jump is retargeted before the relink
  (`retarget known`), so only the threaded edge counts.
- **Late temporaries.** Class L is gone before the value-numbering walk and makes no `commute` line. A class-V body
  reaches it, so every node in it takes a `tv` number. In l7.cpp the later sums use `tv128`/`129`/`142` with no test,
  with `if (1) { S1 }` and with a dead `if (0) {...}` ahead, `tv161`/`162`/`175` with `bool t = true; if (t) { S1 }`,
  and `tv169`/`170`/`178` with a dead `bool d = false; if (d) {...}` ahead. So a class-V wrapper moves the late
  temporaries even round live code, here by a whole pool (+33).
- **Register priority:** none of them
  ([11-25-1407](2026-11-25-1407-no-code-less-test-changes-register-priority-a-blocks-colouring-weight-is-1-shifted-by-its-loop-depth-not-the-inliners-frequency.md)).
- `freq block=` numbers and the front end's `$L` labels count every class's raw blocks, so any code-less test
  renumbers them (two more per wrapper). Only the order of the surviving blocks reaches the bytes.

So the least a site needs, by mechanism: a call kept out of line needs a raw-IL branch dominating it (any class, but a
class-V spelling may move the layout too, so class L is the safe probe); split members' or locals' numbers need one IL
reference before the point (any class, `if (0)` included); late temporaries (`tv` ranks, 1024 wraps) need the body to
reach value numbering (class V only, or live code C2 merges); a layout needs an edge that survives the relink (class V
or T). Find the mechanism with the class swap
([11-25-1407](2026-11-25-1407-swap-only-a-code-less-tests-class-to-find-which-pass-it-steers.md)), then ask whether live
code with no instruction can give that event. At these six it can't, so cfa proved them blocked (numbers posted on each
issue):

- **#3175**, CRoadBlocks::GenerateRoadBlocks (4629e0, roadblocks.cpp:866), layout. The batch has to be finished in the
  depth-first walk before the store, and the walk takes a jcc's target first. The first real test
  (`FindPlayerWanted()->m_nChanceOnRoadBlock`) jumps to the store side in every spelling: C1 jumps away when a condition
  fails, and `A && B` false on A means no road blocks. `if (!A) {...} else if (!B)` and early-outs make the B side the
  target, but then init is an ancestor of the batch, which gives [store, init, batch]. So the batch must be reached by
  an edge walked before the outer test, and as no instruction precedes that test in the binary, the edge must fold
  after the relink: class V or T, which ahead of the outer test is steering. Earlier rounds' early-outs, `!(A && B)`,
  nested and `||` forms are all 0x952 against 0x960, 1127 bytes from +5c.
- **#2820**, CProjectileInfo::Update (738b20, ProjectileInfo.cpp:514), inliner, and it must be class L.
  `GetRandomNumberInRange(0, 100)` (early 43) needs f <= 0.165 against the teargas arm's 0.3125. `bool b = true;
  if (b)` keeps the call out of line too, but survives the relink and moves the layout (2479 bytes, 0xd28). So only a
  compile-time constant test gives the original. Nothing backs one: libGTASA's DWARF has no constant local for the
  function (fx/fy/fz's `const_value 0` are floats and can't make an `if`), Android's text has none, and libGTASA's rows
  leave no level. An `#if` doesn't reach the IL at all.
- **#2303**, CPed::PositionPedOutOfCollision (5e0820, Ped.cpp:472), inliner only: `if (1) if (1)` matches as the
  tagged tests do, so they act through the frequency alone. A readable stand-in needs two raw-IL branches that dominate
  only the comparison and emit nothing. A real test emits a compare the binary doesn't have there, and Get/SetHeading
  rule out a `do`/`while` (inl2).
- **#2739**, CRope::Update (557530, Ropes.cpp:671, the first site), locals numbering: `if (0)` matches. The block only
  numbers WeightSpeed.y, .x, Diff.y, WeightSpeed.z and Diff.z (338 to 345) ahead of DotPr (346) and Diff.x (347). No
  live statement can do it with no instruction
  ([11-25-1407](2026-11-25-1407-a-split-member-is-numbered-at-its-first-direct-read-in-the-callers-il-and-reads-through-inline-operators-dont-count.md)).
- **#2748**, CReplay::ProcessLookAroundCam (45d760, replay.cpp:1239), locals numbering: `if (0)` matches. The y and z
  sums take the target first only when CamPos.y and .z are numbered before the target temporary (x is forwarded from
  Offset and takes it first anyway, as in the original). The binary has no instruction between Offset's copy and the
  add. New forms: CamPos built by its constructor with no Offset, 665 bytes (0x653); CamPos declared at the top with
  Forward/Up/Right, 572 (the same as no read). A 13-form scratch sweep (t/l6.cpp) gives target-first sums in isolation,
  and each of those forms was already measured in the real function to change the frame or the copy (8 to 115 masked;
  pad2, fmc, jnt). CDebug::DebugLog, the repo's one empty debug hook, is varargs, so cl never inlines it and it leaves
  a call.
- **#2740**, CAEBankLoader::UpdateVirtualChannels (4e0450, AEPCBankLoader.cpp:400), late temporaries: `if (0)` gives
  the no-block bytes (15 at +5b). The Bank/NumSounds address is `tv301 (slot * 0x12d4) + tv303 (m_pBankSlotData)`
  without the block and `tv1022 + tv1024` with it. A temporary ranks `(n * 64) mod 65536`, so the slot goes first only
  once the base's number wraps past a multiple of 1024: the slot at 1022 or 1023 mod 1024, which is 721 or 722 more
  late temporaries ahead of the address. That's a count, not a form; a bracket or a named float gives about 1 each,
  and an expression written again that C2 merges moves late numbers by whole pools (32) with no code, which can't
  give the residue mod 32 this needs (esc, #4136, and mrl,
  [11-25-1543](2026-11-25-1543-an-expression-written-twice-that-c2-merges-adds-early-temporaries-and-leaves-no-code-so-it-moves-every-late-number-by-whole-pools-only.md)).
  The other way, the base value-numbered before the slot, needs an earlier statement that loads m_pBankSlotData alone,
  and the PC-only function has none. Measured: a `tBankSlot *` local for m_pBankSlotData before the loop (276 bytes
  from +0), at the loop's top (261, 0x12f), and a per-slot pointer at every access (202, 0x12e). The dead store at
  AEPCBankLoader.cpp:501 is removed by dead-store elimination and keeps the doubled value a definition of
  LoopStartOffset, which no live statement does without code (fmc's 11 forms).

cfa's kit is `~/.cache/gtasa-pc/fm/cfa/kit/`: `lgt.sh` (a logging compile of a scratch file in `fm/cfa/t`, with log,
object and `/FAsc` listing), `vlg.py` (a logging compile of a worktree file with a variant applied, then restored),
`vv.py` (a variant through try-func on the whole file), `norm.sh` and `fn.sh` (one function's instructions from an
object or a listing, for identity checks).
