# RenderWare's SDK objects are an exact compile target

Folded into docs/decompiling.md#vc6s-inliner on 2026-11-14.

Family: tools

**Symptom:** a RenderWare draft won't match and its notes blame "the SDK's compiler". The SDK's own objects
(`deps/rw36/RW36/Graphics/rwsdk/lib/d3d9/release/*.lib`, extracted with `rwsdk/arx.py`) are built by the same VC6
(12.00.9044) as our RenderWare, with `/G5` (each object carries `#pragma comment` strings `_MSC_VER==1200; _M_IX86==500`,
`rwLIBRARYCURRENTVERSION:0x36003` and the build date, Oct 3 2003). For 53 of the 55 RW drafts with an SDK counterpart the
SDK object's function is the original's code, relocations, padding and jump tables aside. Each `.c` has a Perforce rcsid
string (`$Id: //RenderWare/RW36Active/rwsdk/world/baclump.c#1 $`), and the exe has 89 of them (87 files), so the revision the game
linked can be read off: 77 files have the SDK's revision and 10 an older one (baclump, babinary, babinfrm, bacamera,
bacolor, baresour, batkreg, d3d9convrt, d3d9dxttex, d3d9vertexshader). Even in those most
functions are unchanged; the two drafts whose SDK code differs are `_rpD3D9GenerateVertexShader` (75f0b0, 361 of ~2100
instructions) and `RwD3D9RasterStreamReadDDS` (81f360, 825), where the SDK object is only a hint. The objects hold no
types, locals or line numbers (`.debug$S` has only the object's path and the compiler; there's no `.debug$T` and no COFF
line numbers), but their symbol tables name every static function and static variable, their function order is VC6's
emission order for the original source (ours is the same in rpmatfx.c and d3d9convrt.c), and each
function has a `.debug$F` FPO record: frame size and parameter count in dwords (the declared parameters, used or not),
prologue length, saved registers and whether ebp is used as a register.

**Try:** compile the unit as the build does (`run-tool --repo <wt> logging-cl.py --vc6 /nologo /c /O2 /Gy /GX /MT /G5 /Ob2
/DNONMATCHING /Isrc /Ideps/rw36/RW36/Graphics/rwsdk/include/d3d9 /d2Fg<log> /Fo<obj> <src>`) and diff it against the SDK
object instead of the exe: both are objects, so relocations compare by name and there's no address noise. Helpers in
`/home/owner/.cache/gtasa-pc/helpers/sdk/`: `oc.py ours.obj sdk.obj _Symbol [-v|-a|-m|-c]` (one function; `-m` masks
registers, `-c` diffs the call lists), `allf.py` (every function of the object), and `sim.py <log> <sdk.obj> [ours.obj]
--search fn,fn --range lo:hi [--k 2]`, which rebuilds VC6's inliner trees from the log, checks that replaying them gives
our object's calls, and searches callee and caller sizes for ones that give the SDK object's calls across the whole file.
A call list that differs means inline budget: in rpmatfx.c braces round single-statement `if` bodies and `!= NULL` on
the texture tests gave `MatFXMaterialStreamRead` (811410) and `MatFXMaterialCopy` (810d20) the SDK object's calls
(266 -> 173 and 123 -> 107 instructions off it), and in d3d9convrt.c the four 16-bit conversions written out in
`D3D9Raster16LinearSetFromImage`'s arms gave `_rwD3D9RasterSetFromImage` (8001e0) its calls (428 -> 79). `triage.txt`
there has every RW draft's distance from its SDK object, masked and unmasked.
