# A vector initialised from another's three fields adds frame references to the source

Family: locals

**Symptom:** a CVector local's frame slot is one or two references short (frame-model.py `whatif` says +1 to it, or to
a variable sharing its slot, gives the original's slot order), and the variable is copied whole into another vector
(`CVector b = a;`) that cl forwards field by field.

**Try:** `CVector b = CVector(a.x, a.y, a.z);` (or `CVector b(a.x, a.y, a.z);`) counts each field read against `a`'s
slot: in CTaskUtilityLineUpPedWithCar::ProcessPed (6513a0) vecOffset went from 35 to 37 references (key 2916 -> 3083)
and the frame became the original's, while `CVector(a)`, `b = a;` after the declaration, `-=` and per-field or
by-reference copies elsewhere moved nothing. It isn't free: `a`'s fields stop being forwarded as coloured ranges into the
copy, so the copies take round-robin scratch picks and the scratch registers after them can come out one turn off
(6513a0's next two calls). It contradicts a libGTASA row with no constructor rows at the copy, so it's an invented
form.
