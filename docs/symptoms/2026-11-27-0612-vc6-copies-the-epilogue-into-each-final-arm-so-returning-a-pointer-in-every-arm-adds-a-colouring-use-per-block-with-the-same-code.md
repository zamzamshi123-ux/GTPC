# VC6 copies the epilogue into each final arm, so returning a pointer in every arm adds a colouring use per block with the same code

Family: locals

**Symptom:** a long-lived pointer that a VC6 function returns loses its register to two other ranges, and nothing
inside the blocks where it's short adds references without changing the code. RwD3D9RasterStreamReadDDS (81f360,
#3039) is the case: with the plain DXT1 scan raster's colouring priority is 128, below the read path's two size webs
(160 each), so raster doesn't get esi (129 listing lines off). dxt's byte-neutral levers reached 148
([11-27-0447](2026-11-27-0447-vc6-weighs-a-block-by-its-loop-depth-times-the-ranges-it-references-and-once-the-blocks-code-is-fixed-only-three-kinds-of-change-keep-the-bytes.md)).
Until #4227 main copied the scan's height test into the width arm and reached its bodies through labels (tagged).

**Try:** look at the exe's epilogues. The original has six, one at the end of each final arm of the alpha and format
tests (`mov eax, esi / pop edi / pop esi / pop ebp / pop ebx / add esp, 0e0h / ret` at 81ff05, 81ff23, 81ff7c, 81ff9e,
81ffbe and 81ffcf, aud99): VC6 tail-duplicates the epilogue into each arm after colouring, whether the source has one
return or six. Written as `return raster;` at the end of each arm, with the trailing return dropped (dx2, #4227; main's
d3d9dxttex.c:1473, 1480, 1490, 1498, 1506 and 1511), each return is a use of raster in a block of its own at colouring
time, and the code after duplication is the same. The DXT1 scan is the plain width and height tests (main's
d3d9dxttex.c:1377-1400). dx2's lever table (zsrv's scratch `fm/dx2/d`, plain scan, raster's priority / listing lines
off):

| form | raster | lines |
|-|-|-|
| plain | 128 | 129 |
| RwRasterUnlock in both read arms (dxt) | 136 | 129 |
| a return in the two DXT1 alpha arms | 140 | 129 |
| a return per FOURCC format arm and at the RGB(A) arm's end | 150 | 129 |
| a return in the four FOURCC leaves | 160 (a tie, which raster loses) | 129 |
| the four FOURCC leaves and the unlock | 168 | 0 |
| **all six arms (landed)** | **174** | **0** |
| all six and the unlock | 182 | 0 |
| returns in the two RGB(A) arms only, the final return dropped | 198 | 720 (the code changes) |

This is the second of the three byte-neutral kinds in the block-weight rule (a statement VC6 tail-duplicates into its
predecessors after colouring), found by asking which statement the exe has at every join. The quick check: when a
short pointer is the return value, count the exe's copies of the epilogue. If each final arm has its own, a return per
arm adds one use per arm.

It's readable with no tag (aud99, #3039 7211046796): a return per arm is exactly what each arm executes, like class S1
(#3514), and an early return is on CONTRIBUTING's plain list. It is the only function in src/RenderWare whose if/else
arms each return the same variable (about 320 end with one `return x;` after a block), and the SDK has no source body
to compare with (deps/rw36's RWRETURN is `return(value)` in release). #3039 is closed.
