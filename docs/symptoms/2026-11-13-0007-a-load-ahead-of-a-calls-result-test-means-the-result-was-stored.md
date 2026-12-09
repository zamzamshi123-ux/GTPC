# A load scheduled ahead of a call result's test means the result was stored first

Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.

Family: order

**Symptom:** right after a bool call, the original loads a value (`fld [col.z]`) before `test al, al`, and on the
`return false` path pops it again (`fstp st(0)`), where cl gives `test al, al; je` first and the load after it. Android
tests the call straight in the `if` (`if (!ProcessVerticalLine(...)) return false; ZFloor = col.z;`). Seen in
`CCarEnterExit::IsRoomForPedToLeaveCar` (6504c0): Android's forms are 152 to 249 bytes off.

**Try:** cl doesn't hoist a load above a test that returns, so the source read the value before testing the result:
keep the call's result in a bool and test it after the read (`bool bHit = PVL(...); ZFloor = col.z; if (!bHit)
return false;`). Whether it's one bool reused for both calls or one per call gives the same bytes. That's the
original's statement order, not a workaround (#713 closed).
