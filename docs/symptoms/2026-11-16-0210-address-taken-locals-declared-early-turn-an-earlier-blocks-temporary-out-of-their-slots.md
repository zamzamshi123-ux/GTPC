# Address-taken locals declared early turn an earlier block's temporary out of their slots

Family: locals

**Symptom:** a small temporary from early in the function (a FindPlayerCoors copy, one reference) shares the slot of a
local the original keeps it out of, and frame-model.py says the slot it joined was simply the newest it could share.
`CReplay::ProcessLookAroundCam` (45d760) with `Dir *= 0.25f; CamPos += Dir;` (which the original's code needs, the
product's z stored into Dir.z): Dir's 9 references put its slot ahead of Forward's and Right's in the list, so the first
block's `$T` fell into Right's slot, where the original has it in Offset's and Dir's, and Forward and Right swapped (18
masked). A reference count that would fix it (Forward +1, Right +2) has no source.

**Try:** change the liveness instead of the counts. A local whose address goes to a call is live from the start of its
block (docs/symptoms/2026-11-13-1426-*), so declaring it at the top of an enclosing block makes it live with that earlier
block's temporaries, and the packer's newest-slot search skips its slot. `CVector Forward; CVector Up; CVector Right;`
at the top of the `if (bAllowLookAroundCam)` block (Forward and Right are Normalise's and CrossProduct's arguments) put
the `$T` into Offset's and Dir's slot and matched 45d760 (FAKEMATCH #2748, as nothing backs the placement). Work it out
with `frame-model.py show`: find the slot the variable should have been refused by and the local that would be live
with it if it started earlier.
