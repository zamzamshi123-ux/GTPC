# CEntity's model flag tests (gc4)

**Done** (#4): `CEntity::HasPreRenderEffects` (532b70) and `CEntity::DoesNotCollideWithFlyers` (532d40) match with a
`CModelInfo::GetModelInfo` call for each flag getter, as Android has them, in place of one local pointer. New symptom
file: the local made cl share one load of `m_flags` between the two tests.

**Found on the way:** a bitfield for `MI_DONT_COLLIDE_WITH_FLYER` read through a cast pointer matched
`DoesNotCollideWithFlyers` too, and the same bitfield in a union with `m_flags` in BaseModelInfo.h didn't (cl shares
the load across the union), which is what showed the shared load was the difference. No header changed.

**Tried, left** (no new idea found): `CBrightLights::Render` (7241c0: vertex 2's y order, with the terms swapped,
parenthesised, through locals and with the arrays moved or padded), `CCheckpoints::Update` (7229c0: a ternary, a
reference, a pointer and a local for the size), `HandlePadButtonDown` (7448b0: seven forms of the pad test),
`CRadar::TransformRadarPointToScreenSpace` (583480: thirteen forms of the centre's sum), `GetTextureCorners` (584d90:
Android's form, 101 to 107 bytes off), `DoRWStuffStartOfFrame_Horizon` (53d7a0: the tan and the ratio inline, as
locals and through `tan`/`tanf`).

**Also done** (#25): `CPathFind::FindNodeCoorsForScript(CNodeAddress, bool *)` (4505e0) matches with the Width test's
`return` on its own and an `else` round the rest, as in
[the else symptom](../symptoms/2026-11-11-1230-an-else-after-the-first-return-keeps-its-copy-of-the-shared-return.md):
the `||` of the Width and NumberAdjNodes tests kept one copy, and `else if` for the second test matches too. The other
overload (450780) is still its one Width compare (`mov al` and `cmp al, bl` against `cmp byte ptr [esi + 16h], bl`);
an `else` and the positive test didn't change it.
