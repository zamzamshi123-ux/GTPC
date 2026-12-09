# VC6: an offset added ahead of a load is a pointer the source reads through more than once, and it turns the scratch registers

Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.

Family: order

**Symptom:** a RenderWare draft under VC6 reads a plugin's member with the offset in the address
(`mov ecx, [_RwD3D9RasterExtOffset]; mov eax, [eax + ecx + 18h]`), where the original adds first
(`mov edx, [_RwD3D9RasterExtOffset]; add eax, edx; mov eax, [eax + 18h]`). The value is tested against three constants
in an if chain. Further down, a call's argument is loaded into edx where the same call at the top of the function has
it in eax, so the two calls aren't merged and the function is 17 bytes long. `D3D9Image32GetFromRaster` (7ff450). A
local for the pointer with the member copied to a second local changes nothing.

**Try:** keep the pointer in a local and read the member through it at each test
(`rasExt = RASTEREXTFROMRASTER(raster->parent); if (rasExt->d3dFormat == A) ... else if (rasExt->d3dFormat == B) ...`),
with no local for the member. A pointer with several uses gets its add on its own; VC6 then makes one load of the three
reads, which is what the original has. The add's register is one more turn of eax, ecx, edx (the offset in edx for
ecx), and every scratch register after it follows: the last arm's argument comes out in eax and VC6 merges the two
calls. So a call that isn't merged with its twin can be a register turn from some way above, and the tell is the first
scratch register that differs. 7ff450 matched with this and the palette loop's source stepped after its store
(docs/symptoms/2026-11-13-1147-vc6-an-arm-threaded-*, its last paragraph).
