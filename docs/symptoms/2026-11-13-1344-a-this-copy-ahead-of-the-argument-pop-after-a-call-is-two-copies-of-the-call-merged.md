# A `this` copy ahead of the argument pop after a call is two copies of the call, merged

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: flow

**Symptom:** `f(0)->Method()` comes out as `push 0; call f; add esp, 4; mov ecx, eax; call Method` and the original has
`mov ecx, eax` ahead of `add esp, 4`, with nothing else different. The scheduler's log has the two as tied nodes (the
same priority, 7168 in `WinMain`, 748710), so it issues them in the block's own order, and in the draft's block the
pop is first (`n=3 add esp, 4`, `n=4 mov ecx, eax`). No way of writing the one expression moves it (brackets, casts, a
local for the pointer, an inline: ch2's list in osw.cpp).

**Try:** look for a second copy of the code that the original merged. The built exe has `call; mov ecx, eax; add esp,
n; call` in eight matched functions, and in the three whose source was read the call is the shared end of two arms:
`CVehicle::FirePlaneGuns` (6d4d30, `GetPad(0)->StartShake(...)` and `GetPad(1)->StartShake(...)` in an if/else if,
where the log has `n=2 mov ecx, eax`, `n=3 add esp, 4`), `CDarkel::DealWithWeaponChangeAtEndOfFrenzy` (43d7a0, both
arms end in `FindPlayerPed(-1)->SetCurrentWeapon(...)`) and `CCrime::ReportCrime` (532010, `FindPlayerPed(-1)->
SetWantedLevelNoDrop(1)` and `(2)`); the other 214 places where `GetPad` is followed by a `this` call have the pop
first. In `WinMain` the skip test of the title movies sat under `case 2: case 4:`; written once under each label, with
the same text, cross-jumping leaves the one block both table entries point at, the copy is ahead of the pop, and the
function matches (FAKEMATCH #2252, as nothing says the copies weren't a shared macro or inline). ch20's
generator of such splits (2026-11-13-1303) takes the `#ifdef NONMATCHING` blocks, and this draft was outside one, so
drafts left outside need it by hand. Splitting the `||` chain into an if/else if at its second or third test left the pop
first.
