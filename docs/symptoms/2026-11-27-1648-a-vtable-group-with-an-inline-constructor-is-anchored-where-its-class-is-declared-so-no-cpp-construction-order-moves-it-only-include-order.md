# A vtable group with an inline constructor is anchored where its class is declared, so no `.cpp` construction order moves it, only include order

Family: classes

**Symptom:** a unit's vtable groups (an inline constructor's copy, its class's in-class virtuals, then `??_G`) are each
internally right, but the groups come out in another order than the original's, or after another header's copies.
EventHandler.obj before #4261: the original's groups run Duck (TaskSecondary.h, 4b8500), SimpleGoTo and
AvoidOtherPedWhileWandering (TaskGoTo.h, 4b8510-4b8530), BeHit and StealthKill (TaskAttack.h, 4b8540-4b8570),
CPedIntelligence (4b8580-4b8660), TaskBasic.h's and TaskCar.h's (4b8670-4b8ad0), CPointRoute (Route.h, 4b8ae0),
FollowLeaderInFormation (TaskSeekEntity.h, 4b8b00), GetUp and Fall (TaskJumpFall.h, 4b8b10-4b8b40), SmartFleeEntity
and GangFollower (4b8b50-4b8b70); ours came out in the order EventHandler.cpp included those headers.

**Try:** read an inline-constructor group's place as its class's declaration slot, which is cp4's v1/v6 anchor
([11-27-0958](2026-11-27-0958-cl-13-writes-an-implicit-members-copy-at-its-first-users-slot-and-holds-the-user-and-a-classs-virtual-inlines-after-the-first-vtable-store-in-body-order.md)),
now with controls for what doesn't move it (vt1, #3750 7220060156; aud109's s2-s4, #3750 7221037742; real cl 13 from
deps/vc7, `/O2 /Gy /GX /MT /J`, no `.pch`, zsrv's scratch `fm/vt1/t`, `fm/aud109/t`):

```cpp
// s1: header order A1, A2, A3; a held function constructs them A3, A1, A2
struct A1 : B { A1(int a) { y[0] = a; } virtual ~A1() {} virtual int T() const { return y[1]; } ... };
struct A2 : B { A2(int a) { y[0] = a+1; } ... };
struct A3 : B { A3(int a) { y[0] = a+2; } ... };
int later(int);
B *big(int c) {                       // held: it calls later(), defined after it
  switch (c) { case 1: r = new A3(c); break; case 2: r = new A1(c); ...; case 3: r = new A2(c); break; }
  x[0] = later(c); return r;
}
int later(int c) { return c * 3; }
```

| test | change | groups come out |
|-|-|-|
| s1 (vt1) | as above | A1, A2, A3 |
| s2 (aud109) | nothing held | A1, A2, A3 |
| s3 (aud109) | classes declared A2, A3, A1 | A2, A3, A1 |
| s4 (aud109) | `A2::A2` out of line, defined after `big` | A1, A3, `Set`, then A2's group at its constructor's definition, then `later`, `big` |

So first construction, a held constructing function and the `.cpp`'s definition order don't place an inline-constructor
group; its class's declaration slot does, and only an out-of-line constructor moves the group to that constructor's
definition. In a unit, the groups' order is the order their headers are parsed: include order, and the headers'
own includes. vt1's `vtg.py` over the whole game: 458 groups have the original's members, order and predecessor, and
80 don't; in EventHandler none differs in its members or their order.

#4261 (vt1, merged as 8a8931c0a) changed EventHandler.cpp's include list only: TaskSecondary.h, TaskGoTo.h and
TaskAttack.h ahead of PedIntelligence.h, and Route.h, TaskSeekEntity.h and TaskJumpFall.h right after TaskCar.h
(EventHandler.cpp:16-29; Events.h stays last, at :64). The original's 158 copies from 4b84e0 to 4b8b70 come out in 19 runs instead of 27, pairreg
4 fixed and 0 reversed, same bytes. seq3, `.text` and `.rdata` don't move: Events.h's 89-copy block (4b7ee0-4b84d0 in
the original, ahead of all these) stays last and is the longest kept run, and it stays last because
CEventLeaderExitedCarAsDriver's constructor copy (4b89a0) moved alone takes its vtable (85b988) out of place in
`.rdata` (#4242). The backing is the unit's own copy run, as in #4239 and #4256; Android's EventHandler.cpp has the
old order with Events.h at its :13, so it doesn't back this one. The same header order shows in script8 and script9
too: TaskSecondary, TaskGoTo, TaskAttack, PedIntelligence, TaskBasic, TaskCar, Route, TaskSeekEntity, TaskJumpFall,
then TaskFlee and TaskGangs.
