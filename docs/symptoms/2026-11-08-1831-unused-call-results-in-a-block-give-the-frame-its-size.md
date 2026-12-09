# Out-parameters nobody reads again sit in a block of their own

Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.

Family: locals

**Symptom:** a function that passes a dozen locals' addresses to one call and uses only some of them afterwards has a
frame bigger than the original's by the temporaries' size (0xf0 against 0xd4 in `CCam::Process_DW_PlaneCam3`, 51d100,
#26), and the original puts a later `pHitEntity` in the slot of `pVehicle`, one of the unused results, and a vector
temporary in another (`targetAngMotion`'s).

**Try:** declare the results that aren't read after the call in a block around it, with the call: the frame came out at
0xd4 at once. The slots still come out in another order there and the function stayed a draft, so it's only part of the
answer, but it shows the original's dead locals end before the rest of the function.
