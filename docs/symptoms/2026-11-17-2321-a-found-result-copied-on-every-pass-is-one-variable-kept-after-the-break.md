# A found result copied on every pass is one variable kept after the break

Family: locals

**Symptom:** a search loop only matches with `Found = Temp;` right after `Temp = ...;` on every pass (symptom
2026-11-17-0655), so the original holds the result in one slot from the loop to the shared tail (`mov bp, [esp+58h]`).

**Try:** drop the copy and the second variable's uses: let the loop's variable carry the result past the `break`, and
assign it (not `Found`) in the not-found arm and at the tail. Keep the other declaration Android has, unused: removing
it costs the locals count (in CCarCtrl::PickNextNodeRandomly, 42de80, 734 bytes, the same as removing the pad). Both
namings match there: `TempLink` throughout (Android's loop text unchanged, `TempLink = NewLink;` in the turn-around,
`NewLink = TempLink;` at the tail; FoundNewLink unused), or `FoundNewLink` in the loops (TempLink unused). The code
was kept with TempLink, which changes fewer of Android's lines. That removed the three copies of FAKEMATCH #3014; its
pad and loop 1's clear order are still needed (the clears in Android's order cost 2 bytes at 42e103 either way).
