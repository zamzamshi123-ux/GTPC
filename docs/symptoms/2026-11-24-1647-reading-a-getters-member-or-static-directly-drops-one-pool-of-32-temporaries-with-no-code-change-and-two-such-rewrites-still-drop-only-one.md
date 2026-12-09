# Reading a getter's member or static directly drops one pool of 32 temporaries with no code change, and two such rewrites still drop only one

Family: order

**Symptom:** a dead block or probe is there only to move C2's temporaries a whole pool, and you need some 32 to 74
fewer temporaries ahead of a site, with the code the same. `CCarCtrl::UpdateCarOnRails` (436540, #2730) without its
dead block has the seed at tv1085 and link2 at tv1098. The original's order needs the seed at 1011-1023 mod 1024,
62 to 74 fewer.

**Try:** replace inline getters with the reads they wrap. Each getter costs early temporaries of its own, which can
open a pool of 32
([11-14-2001](2026-11-14-2001-c2-opens-a-pool-of-32-numbers-when-a-symbol-class-runs-out.md)). c2t (#4092) measured
two rewrites, each with the code otherwise unchanged (91 bytes at +23f, as without the block):

- `CTimer::m_snTimeInMilliseconds` read directly in place of the five `GetTimeInMilliseconds()` calls;
- `->CoorsX / 8.0f` written out for the four `GetCoorsX()`/`GetCoorsY()` arguments of the CalcCurvePoint call.

Either one drops one early pool, putting the seed at tv1053 and link2 at tv1066 (-32). Both together are still -32, as
are direct `m_vecMoveSpeed` stores for SetMoveSpeed and a direct `m_vehicleType` read. Here the rewrites didn't add up,
so expect them to pay one pool, not one each. #2730 needs about two and stays tagged. Link-pointer locals moved it
further (-96, -356), but the code changed. In `CVehicle::FlyingControl` (#2881) the three `m_fTurnMass` reads written as
the inlined `GetTurnMass()` left the numbers as they were and changed the code. So measure each getter. The reads are
plain code a person would write, so a rewrite that lands needs no tag. Kit: `~/.cache/gtasa-pc/fm/c2t/cc/meas.py` (the
seed and link2 temporaries from the commute lines).

**Why only one, and where the rule stops (tvn, no PR).** tvn read the pool map of UpdateCarOnRails without its dead
block (main 62feace51), using the ida/pool kit's symbol hooks on the logging compiler. The early temporaries fill 24
pools, but the last pool holds only 2, so that class's deficit is 2. Five timer reads written directly cut 5 early
temporaries, which empties that pool, and the other pools follow (seed tv1053). After that the deficit is 29. The four
CoorsX reads cut 9 more and leave it at 20. A second pool needs 19-20 more early temporaries, or 22 fewer
locals-class symbols at the locals' peak (86 of 96 live, deficit 22). So "a getter costs a pool" is a deficit effect:
it works only next to a pool's edge. Before counting on it, run the pool kit's `slack.py` on the function's log
(`~/.cache/gtasa-pc/ida/pool/kit/`). It prints each class's slack and deficit at the point that matters.

The locals' peak there comes just before the late pass. It holds the 10 FindLinkPointer calls' by-value
`CLinkAddress` parameter with its split member, 2 symbols per call. `SetMoveSpeed(CVector(0.0f, 0.0f, 0.0f))` holds
6 per statement (carctrl.cpp:2125, 2136). These are the inliner's kept parameters: a member read the callee reads
twice isn't replaced by its argument, so it stays live
([11-15-0217](2026-11-15-0217-what-an-inlined-call-holds-in-the-locals-class.md)). The readable cuts to the locals
change the code:

- the unused `Result` gives -2 with no change, but Android has it;
- the two zero speeds as three `m_vecMoveSpeed` member stores give -12, with 0x4ff bytes off;
- CalcCurvePoint's four links written out as `ThePaths.pLinks[...GetRegion()][...GetIndex()]`, the form
  carctrl.cpp:786 uses, give -8, with 0x514 bytes off. With FindLinkPointer's body written out, C2 shares the link's
  address and index with the statements round it, which changes code as well as numbers.

Together with one direct read these reach the window (seed tv1021, link2 tv1034), but 976 bytes off, so #2730 stays.
Kit: `~/.cache/gtasa-pc/fm/tvn/kit/` (`pv.py` compiles a variant with the pool hooks and prints the slack, `c1t.py`
gives a class's timeline and `peak.py` the live set at its peak).

The same check covers the other way round. In `CVehicle::FlyingControl` (#2881), using `GetMass()`/`GetTurnMass()`
in place of the member reads adds early temporaries. 28 of the 36 sites are byte-neutral one at a time with the dead
statement in. Without it, the last 21-24 neutral sites as getters fix the difference at +163, but 6 bytes stay at
+73e, where one dot product's two products load the other way round. Android reads the members directly there anyway.
In `CMenuManager::PrintMap` (#2970), the probe moves no pool count: the early class has no slack either way. (It does
decide which class opens pool 1024 first, which moves the CRect's `$T`s by 32: lds, #4139,
[11-25-1543](2026-11-25-1543-printmaps-probe-moves-the-crects-t-numbers-as-its-early-temporary-wins-pool-1024-from-the-locals-so-read-the-t-numbers-before-calling-a-probe-no-numbering.md).) `CCollision::TestSphereTriangle` (#2721)
reads CColSphere's and CColTriangle's members, which have no getters. All four tags stay.
