# An inlined call's call_line places an assignment, and locals on one declaration line are one declaration

Family: locals

**Symptom:** a local was declared and assigned later (see
[the declared-then-assigned rule](2026-11-20-0709-a-dwarf-local-whose-declaration-line-has-no-row-and-no-inlined-call-was-declared-then-assigned-later.md)),
and you need to know which line the assignment was on, or whether several locals were declared together.

**Try:** take the line from the `DW_AT_call_line` of the initialiser's inlined call (`DW_TAG_inlined_subroutine`
under the function). The rows on that line are usually empty, so their columns rarely confirm it, but where rows exist
they sit exactly at the right-hand side of `\t*name = `, the tabs counting one each (dcl, #3560): gamelogic.cpp's
`CGameLogic::PassTime` at columns 12, 10 and 9 for `Minutes = `, `Hours = `, `Days = `, and
`CVehicle::FireFixedMachineGuns` at 12 for `\t\tLength = ` (its 39s are the `.x`/`.y` of `GetMatrix().GetForward().x`, not
where `name = ` ends). Several DWARF locals with the same `decl_line` and no row on it were
one declaration with several declarators. FireFixedMachineGuns has `ForwardX`, `ForwardY` and `Length` all on 3897:

```cpp
float ForwardX, ForwardY, Length;

ForwardX = GetMatrix().GetForward().x;
ForwardY = GetMatrix().GetForward().y;
Length = MAX(0.1f, CMaths::Sqrt(ForwardX * ForwardX + ForwardY * ForwardY));
```

PassTime, CalcTargetPositions, FireFixedMachineGuns and GetCurrentCJMood took the DWARF's declaration lines and the
rows' assignment order that way, with the same bytes. Where the inlined record sits in another statement's line, or
there's no inlined record at all (PedGroup's `pIntelligence` x6, CBirds::Update's `Rotation`, FixHeading's `vPed`),
the evidence is ambiguous and dcl left the text alone.

**It pairs a local with no location too (nol9, #3830).** A DWARF local with no location and no row on its line
looks like nothing backs it. If an inlined call's `DW_AT_call_line` is the local's `decl_line`, that call was its
initialiser, and the declaration is backed as `T x = call();`. `FindUpgradeCB` (6d3370, Vehicle.cpp:4957) has
`upgrade` (7983) with no location, and `CAtomicModelInfo::GetUpgradeId` is inlined under the same block with call line
7983. The if's row is 7985:14. nol9 added `int32 upgrade = pUpgradeInfo->GetUpgradeId();`, same bytes. Most of the
other 100 no-location items nol9 read (nol6's list, without the fragile units) had neither a row nor a call line at
the declaration, or sat in code where PC's body differs from mobile's, and stayed out
(`~/.cache/gtasa-pc/fm/nol9-result.txt`). icl (#3839) then swept
the call-line rule over 9,147 matched functions and moved 24 declarations onto their initialisers' lines, same bytes
(its PR body lists them and the loop-form leads). No location doesn't mean the local was never set, either
([11-22-1543](2026-11-22-1543-a-located-dwarf-local-holding-a-call-result-our-text-indexes-with-directly-is-a-named-copy-pc-folded.md)).

**The declaration can move down to the call, and cl doesn't care (icl, #3839).** When an inlined call's call line is
a local's decl_line, the original wrote `T x = f();`. cl 13 gives the same bytes for that as for our `T x; ... x =
f();`, even where the declaration moves below a statement or past an early return. All 24 of icl's moves kept the
bytes. In `CRunningScript::ShutdownThisScript` (465aa0) `pPed` and `pObject` went below `pLocalVariable`'s statement
(DWARF 3669/3688, script.cpp:1671/1684). `CTaskSimpleClimb::CreateColModel` (67a890) declares `pColData` after `AllocateData` (3401, TaskJumpFall.cpp:2834), and
`CTrain::ProcessControl` (6f86a0) declares `fBuoyancyFraction`/`fPow` after the flag store (1478/1479, train.cpp:2121-2122). Others are
`const char *pName = strrchr(pFilename, '\\');` (IplStore.cpp:506/527, decl 708/733) and `int32 level =
CTheZones::GetLevelPlayerIsIn();` (streaming.cpp:2909/2940, 5399/5432). lds14 (#3845) then used
`p_newStuntJump`'s decl_line (445), which is CPool::New's call line, to land `CStuntJump *p_newStuntJump =
mp_poolStuntJumps->New();` after a separate pool test in `CStuntJumpManager::AddOne` (49cb40, stuntjump.cpp:239-242).
icl's comparison tool, and the other kinds of mismatch it finds, are in
[11-22-2235](2026-11-22-2235-libgtasas-inlined-call-lines-place-statements-line-diff-cant-and-icls-kit-compares-them-for-every-function.md).

The order of the DIEs that share one such line is no evidence of the declarators' order: r15c lists them in the same
order whichever way they're written (dpos, #3925,
[11-23-1015](2026-11-23-1015-declare-locals-in-the-order-and-place-libgtasas-decl-lines-and-scopes-show-not-in-the-die-order-of-a-one-line-declaration.md)).
