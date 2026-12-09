# A local in two of the original's slots is two variables, and locals the packing can't put together are one

Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.

Family: locals

**Symptom:** a draft with the original's instructions has one more stack slot (`sub esp` 4 bytes bigger), or the same
frame with a group of 4-byte locals in other slots, and no declaration order or scope changes it. `CPed::KillPedWithCar`
(5f0360): `sub esp, 0xcc` against `0xc8`, 2450 bytes of offsets.

**Try:** map every local to the original's offset (the draft's `/FAs` listing lined up with `try-func.py --diff`), and
read two things off the map before any search. A local whose references fall in **two** of the original's slots is two
variables there: `fPedRelativeHeight`'s first store and its `> 0.1f` test were in one slot and the nine references of
the knocked-up arm in another, where Android uses the one float for both. Splitting it gave the original's frame size.
Then take the original's slots as sets and run the packing by hand from the `frame var` lines (most references first,
each variable into the newest slot with nothing live beside it): where a set can't come out of it, some of its members
are **one** variable, whose references add up and move it up the list. The original had {height, `fVehicleTop`} and
{`fVehicleRear`, distance, `fPedSidePos`, `fReqRiseSpeed`}; as separate variables `fPedSidePos` (5 references) always
joins the height's slot (9), packed just before it. With the height kept in `fVehicleTop` (13 references, ahead of
`dirOffset`'s 12) and the distance in `fVehicleRear` (7), every 4-byte variable lands in the original's slot, the
`pVehicle->GetPosition()` temporary included, and the frame matched: `fVehicleTop = (pos + fVehicleTop * up + ...).z;
fVehicleRear = fVehicleFront - fVehicleRear;`. Android reuses other locals for the same values (`fPedRelativeHeight`
and `fVehicleFront`), so which local a value is reused in is this binary's to say.
