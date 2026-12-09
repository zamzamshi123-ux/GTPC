# VC6's cross-jumper keeps the later arm's copy once that copy is inside a do/while(0), so only the deciding arm's wrapper matters

Family: flow

**Symptom:** a VC6 statement macro in the SDK's MACRO_START/MACRO_STOP is what makes the cross-jumper keep the exe's
copy of a shared tail
([11-26-0159](2026-11-26-0159-vc6-cross-jumps-into-a-do-while-0-statement-macros-copy-so-the-sdks-macro-start-stop-picks-which-arms-check-survives.md):
#4167's D3D9CUBEFORMATSET in RwD3D9RasterStreamReadDDS, 81f360). It looks as if every use's wrapper counts, or as if
the macro could be cut down to the one arm that needs it.

**Try:** find the arm that decides. aud71 (no PR) swapped each variant into d3d9dxttex.c on its own and ran whole-file
try-func. The arms are R8G8B8, X8R8G8B8 and R5G6B5 (RGB), then X8R8G8B8, A1R5G5B5 and A4R4G4B4 (RGBA).

| Variant | 81f360 |
|---|---|
| the macro, do/while, in all six arms (landed) | matches |
| the macro with bare braces in all six | 34 bytes, from +22b |
| all six written out, no goto | 34 |
| the macro only in the R8G8B8 arm | 34 |
| the macro only in the RGB X8R8G8B8 arm | matches |
| the macro in the three RGB arms | matches |
| the macro in the three RGBA arms | 34 |
| a bare `do { } while (0);` written into the R8G8B8 arm only | 34 |
| a bare `do { } while (0);` written into the RGB X8R8G8B8 arm only | matches |
| the macro in R8G8B8 and X8R8G8B8 | matches |
| a written-out do/while(0) in all six | matches |

So VC6 keeps the later arm's copy of a shared tail once that copy sits inside a do/while(0), whether or not the earlier
copy is wrapped too. Wrapping only the earlier copy keeps the earlier arm's copy, as wrapping neither does. Only the RGB
X8R8G8B8 arm's wrapper matters (main's d3d9dxttex.c:848), and the other five uses are byte-inert. A bare `do { } while
(0);` in that one arm matches as well, and that would be the steering kind #2672 tags (do/while(0) loops written into a
function body to move the compiler). So don't "simplify" the macro down to one wrapped arm. Used in all six arms, the
wrapper is just how a multi-statement macro is written: the SDK wraps about 130 statement macros in
MACRO_START/MACRO_STOP (46 lines of rwplcore.h, 17 of rwcore.h).

**Inliner node costs** (d3d, the logging VC6 on a test file, read off callee sizes):

| Statement | Nodes |
|---|---|
| an empty statement (what release RWFUNCTION, RWASSERT and RWMESSAGE leave) | 0 |
| `return;` (release RWRETURNVOID()) | 1 |
| `(void)0` | 2 |
| `return(TRUE)` | 3 |
| `do { } while (0)` | 7 |

A MACRO_START macro in an inlined callee adds 7 to the callee's size, and each RWRETURNVOID() closing adds 1. In
d3d9rendst.c, closings in every void function push RwD3D9SetRenderState to 77 nodes and break three functions, so the
original doesn't close every void function that way (#2167, d3d's journal).

**An open question for the maintainer.** D3D9CUBEFORMATSET is invented (named and marked under the naming rule) and
holds a `return NULL;`. The SDK does write statement macros with a return in them: RWRETURN and RWRETURNVOID under
RWDEBUG (rpdbgerr.h:183-199) are MACRO_START/MACRO_STOP blocks ending in a `return`. Those returns are unconditional,
though. No SDK header has a check-or-fail macro, and in release RWRETURN is plain `return(value)` (rpdbgerr.h:268).
Nothing backs a macro here: libGTASA has no D3D9 code, and the SDK object can't show macros. Under the 2026-11-24
ruling it is still a plain form, and aud71 left it untagged. CONTRIBUTING keeps "invented helpers" tagged, and whether
an invented `#define` is one is the maintainer's call. aud71 reads the inline clause as being about inline functions
(their placement, and the symbols they cost in the normal build, which a `#define` doesn't). Invented, marked macros
are untagged elsewhere: FX_RAD2DEG (fxManager.cpp:67) and CALCULATEBUMPEDVERTEX (effectPipesD3D9.c:116). If the ruling
goes the other way, the fix is a `FAKEMATCH (#3039)` note on the `#define`, and the goto removal stays.
