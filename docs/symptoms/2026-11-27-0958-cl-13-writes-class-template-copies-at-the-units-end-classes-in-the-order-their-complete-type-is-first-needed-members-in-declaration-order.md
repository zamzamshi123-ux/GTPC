# cl 13 writes class-template copies at the unit's end, classes in the order their complete type is first needed, members in declaration order

Family: calls

**Symptom:** a run of template copies (`CPool<...>` accessors, `std::vector` members) at the end of an object comes
out in another order than the original's, or own functions that use them come out late. The row in
[decompiling.md](../decompiling.md#classes-vtables-and-exception-handling-classes) on byte-identical template runs
says the classes come "in the order the file first uses" them, and cpo's t11/t14 grouped them by first use
([11-27-0958](2026-11-27-0958-cl-13-writes-an-inlines-copy-where-its-body-is-parsed-so-definition-order-decides-and-every-called-inline-gets-one.md)),
but a first call of a member doesn't always put its class first.

**Try:** read the run with cp3's rules (2026-11-27, #4241; black-box units on the real cl 13, game flags, no `.pch`,
zsrv's scratch `fm/cp3/t/t20-t26` with `kit/cc.sh`, and cpo's t11/t14 re-run):

| test | source | `.text` order |
|-|-|-|
| t11 | globals `T<int> ti; T<float> tf; T<short> ts;`, u1 calls `tf.B()` first | T<int> A, B; T<float> A, B; T<short> A; then u1-u3 (held) |
| t14 | T<float> first constructed in u1, T<int> in u2 | T<float> A, B; T<int> A, B; then the users |
| t22 | pointers only: `pf->B()` in u1 before `pi->A()` in u2 | T<float> A, B; T<int> A, B |
| t23 | members declared A, B, C; bodies outside the class C, B, A; used A, C, B | A, B, C |
| t24 | `T<E>::A` calls `U<E>::X`; u1 calls T<int>::A, u2 T<float>::A, u3 U<float>::Y | T<int>::B, U<float>::Y, U<float>::X, U<int>::X, u3, T<int>::A, T<float>::A, u1, u2 |
| t25 | `template struct T<short>;` between u1 and u2; `f(1.0f)` in u1, `f(2)` in u2 | T<int> A, B; T<short> A, B; f<float>; f<int>; the users |
| t20, t21 | a namespace-scope `V<float> S::b;` mid-file | no flush: the templates stay at the end, the users held |
| t26 | a read of a `static const float` defined later | holds nothing |

- **T1.** Every class-template member and function-template instance is a record at the unit's end. An own function
  or template member that inlines one waits for a later pass.
- **T2. Class order** is the order the specialisations are implicitly instantiated: the first point the **complete
  type** is needed (a global or member of the type, a `p->`, a body that calls a member), not the first member
  call. t11 has T<int> first though u1 calls T<float> first.
- **T3. Inside a class, declaration order**, not body order or use order (t23). For in-class bodies the two agree,
  which is why plain inlines looked like body order.
  It holds among members whose bodies are on the same side of the class's brace: the in-class ones of a round come
  ahead of those defined after the class, whatever the declarations' order
  ([11-27-1530](2026-11-27-1530-cl-13-writes-a-class-templates-copies-in-rounds-each-rounds-in-class-bodies-ahead-of-its-after-class-bodies-so-where-a-body-is-decides-its-place.md)).
- **T4. Rounds.** Members referenced from non-template code are round 1; members first referenced from an
  instantiated template body are round 2, and so on. Each round is class order, then declaration order, and function
  templates come after the round's class members in first-reference order (t24, t25).
- **T5.** An explicit instantiation instantiates the class at its point and emits all its members in round 1 (t25).
- **A call to a function defined later in the file holds the caller** to a later pass, as for any own function
  ([11-26-1812](2026-11-26-1812-inlining-an-own-function-defined-later-in-the-file-makes-the-caller-wait-as-calling-it-does.md)),
  and that's what moves own functions across the template batch.

**PedAttractor.cpp (#4241).** cpo's census had 126 template copies out of order there, but among the template copies
only 5 were. The 126 was the census anchoring on ComputeAttractPos, ComputeAttractHeading and IsApproachable, which
came out ahead of the batch in ours and after it in the original (5ea110, 5ea1c0, 5ea220, after 5e97d0-5ea0b0).
libGTASA's definition order explains the first two: ComputeAttractTime, ComputeDeltaPos and ComputeDeltaHeading are
defined below them (libGTASA's PedAttractor.cpp:273-290 against :234/:249), so the forward calls hold them to pass 2.
IsApproachable has no such cause in libGTASA's order (its inlines are ComputeEffectPos/ForwardDir, GetPosition,
DotProduct and CVector's operators, and t26 rules out a later static const). With the four ComputeEffect* inlines
defined after it, it waits too (main's PedAttractor.cpp:1427-1431, the inlines at 1431-1447; libGTASA has them just
above it, at libGTASA's :1721-1739 and :1745, so this placement is backed only by the original's layout, and the
comment says so):

| PedAttractor.cpp (scratch `fm/cp3/o/pa0..pa3`, `kit/obj.py`) | copies moved | own out of place |
|-|-|-|
| main before #4241 | 23 | 0 |
| libGTASA's definition order | 9 | 1 |
| **the same, ComputeEffect\* after IsApproachable (landed)** | **8** | **0** |
| and CPedAttractor's operator new/delete as inlines in the .cpp after AbortPedTasks (libGTASA's :523/:530) | 5 | 0, but PedGroup's 5f8180 is 9 bytes off |

#4241 took seq3 from 1,001 to 986 (only PedAttractor.obj changed), `.text` in place 90.27% → 90.37%, pairreg 4 fixed,
0 regressed, same bytes. The operator new/delete move needs a backed payment for PedAttractor.h's includers first
(PedGroup's room is -3..+2). PedAttractor's original shows T2-T4 at scale: rounds of {size, `operator*`}, then
{capacity, `allocator()`, the `_Ptrit` constructor, base, `==`, `+`} and so on over the five vector element types in
header order (`CPed *`, CPedTaskPair, `const CTask *`, CVector, `CPedAttractor *`), with `CPool<CPedAttractor>` after
`vector<CPedAttractor *>`.

Leads cp3 left: Pools.obj's 22 (the original has every `CPool<...>::Flush` a round after GetIsFree/SetIsFree, so
Flush is first referenced from `~CPool`'s body, main's Pool.h:59; and it has GetIsFree ahead of SetIsFree and
SetReference for four pools, while main's Pool.h:23-36 declares SetIsFree, SetReference, GetIsFree, so under T3 the
original's Pool.h declared GetIsFree first; Pool.h is count-fragile, measure with cwprobe. The maintainer's agent
cpo has claimed Pool.h, #3750 7215109523), and
AEUserRadioTrackManager's string and vector members (T2 class order). Kit: zsrv's scratch `fm/cp3/kit/` (cc.sh,
obj.py, chunks.py, tplord.py).
