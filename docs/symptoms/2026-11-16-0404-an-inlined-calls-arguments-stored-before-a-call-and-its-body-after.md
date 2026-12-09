# An inlined call's arguments stored before a call and its body after it

Family: order

**Symptom:** the original works out an inline's arguments, stores them as floats, makes an unrelated call, and only
then loads them back for the inline's body: in `CHud::DrawRadar` (58a330) the two matrix reads for
`CMaths::ATan2` go to `[esp+0Ch]` and `[esp+8]` (one through `edx`), the `CVector2D verts[4]` constructor iterator is
called, and the `fpatan` follows. Written as one statement (`float angle = -CMaths::ATan2(...) - PI / 4.0f;`) ahead of
`verts`, cl does the `fpatan` before the constructor and spills the angle; after `verts`, the matrix reads come after
it.

**Try:** give the named float local exactly one use, after the call. cl keeps an inline's parameters when the
arguments are memory reads and its body is a call (`atan2f`, as `sqrtf`), and a named float local with one use is
folded into that use, which carries the inlined body past any call in between while the kept parameters stay where the
call was. `float angle = -CMaths::ATan2(...); CVector2D verts[4]; angle -= PI / 4.0f;` gave the original's sequence
(45 -> 29 masked). A test file shows the same with any call in between (`float a = ...; Ext(); Use(a);`, or
`float b = a;` after `Ext()`). Two uses, or uses only inside a loop, keep the value computed ahead of the call. The
same folding explains a value the original works out late: look for a local with one use. In the same function, a
`CMaths::Min(...)` written twice (a header inline not inlined there) became one call, and the inlined `CRect`
constructor's replaced arguments were worked out in its body's order, left first, as the original (29 -> 12).
