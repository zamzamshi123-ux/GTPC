# VC6 cross-jumps into a `do { } while (0)` statement macro's copy, so the SDK's MACRO_START/MACRO_STOP picks which arm's check survives

Family: flow

**Symptom:** in VC6 RenderWare code, two `if`/`else if` arms end with the same statements (here `format = X; if
(!_rwD3D9CheckValidCubeTextureFormat(format)) return NULL; pixelFormat = Y;` with the same `Y`), and the exe keeps
the LATER arm's copy of the shared tail, the earlier arm pushing its argument and jumping into the other's call. Written
out, VC6 keeps the earlier arm's copy (34 bytes off), and so does a macro of the same statements in bare braces. A `goto`
from the first arm to a join label after the arms was the only fix found (FAKEMATCH #3039).

**Try:** the same statements as one statement macro wrapped in the SDK's own MACRO_START/MACRO_STOP (`do ... while(0)`,
rwplcore.h:1126/1130). The loop wrappers change the blocks the cross-jumper sees, and VC6 then keeps the later arm's copy
with no goto. RwD3D9RasterStreamReadDDS (81f360): `D3D9CUBEFORMATSET(_format, _pixelFormat)` in all six cube map arms
(RGB and RGBA) matches, whole file 0 failed. Front-end costs measured with the logging VC6 on a test file: an empty
statement (what RWFUNCTION, RWASSERT and RWMESSAGE leave in release) costs 0 inliner nodes, `(void)0` 2 and
`do { } while (0)` 7, so a MACRO_START macro inside an inlined callee also adds 7 to the callee's size. d3d, 2026-11-26.

**Narrowed (aud71, no PR).** Only one wrapper decides: the one on the later arm's copy, the RGB X8R8G8B8 arm (main's
d3d9dxttex.c:848). Wrapping only the earlier copy changes nothing, and the other five uses are byte-inert. A bare
`do { } while (0);` in that one arm also matches, and that would be steering, so the macro stays in all six arms
([11-26-0320 cross-jumper](2026-11-26-0320-vc6s-cross-jumper-keeps-the-later-arms-copy-once-that-copy-is-inside-a-do-while-0-so-only-the-deciding-arms-wrapper-matters.md)).
