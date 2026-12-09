# 2026-11-24: cpy5, ScaleAllForced written out, the copy LINK's first .text drift came from (#2781, #3736, #3901)

**Job:** the last two inline copies the original lacks (replay.cpp's `ScaleAllForced`, d3d9raster.c's
`rwD3D9RasterGetTopRaster`), then the movie tool's three `.data` tables. The maintainer's rule of 2026-11-23 applies:
right bytes and readable code are enough, and an unbacked form is tagged FAKEMATCH under its site's issue.

## ScaleAllForced (460630, #2781)

lnk6, fi, cpy3 and cpy4 tried about 300 written-out forms, and every one stayed 1 byte off at +89e: case 18's Extract
test, `test byte ptr [eax + edx]` where the original has `[edx + eax]`. That byte is a `commute` sort of
`add tv1621 $T`: the flag pointer `tv1621` ranks `(1621 mod 1024) * 64`, the GetSlot index `$T` ranks `$T * 32`. The
helper form's `$T`s are 630 to 638 (locals pool 2), 1152 to 1182 (pool 3, opened at case 2's second GetSlot) and 1312
(pool 4, case 18's Extract test only), so only that one test has its `$T` first.

What the forms got wrong is when pool 3 opens. cl 13 numbers the `$T`s as it inlines the GetSlot calls, after it has
read the whole function's IL, so:

- the written-out loops' nodes are early temporaries made while reading, before pool 3 opens, and move it to 1184;
- the forced helper's body was inlined in case 5, after every GetSlot, so its nodes counted only for the late
  temporaries (`tv1621`, and the `1 - Interpolation` product's tv2058), not for pool 3.

The probe's terms move pool 3 and `tv1621` together, so no probe size gives both (written out element by element, pool
3 moves at 27 terms and `tv1621` at 29). Every named local added moves all `$T`s by one, so the counts can't come from
locals either. What moves nodes past pool 3 is an inlined body: a dead `GetSlot` call in the probe, or an inline in
the loop. The camera matrix's loop as `*(CVector *)&(&TheCamera.m_cameraMatrix.xx)[i] *= OldScale;` (CVector's
operator*=, whose copy the unit has anyway) gives the original's walking pointer for that loop and numbers its body
with the inlined calls. NewMatrix's loop through the operator walks a pointer too where the original indexes from esp
(631 bytes), so it stays element by element. With the probe in one local (`int32 Pad0`, 29 terms) and one dead
`pVehicle = CPools::GetVehiclePool().GetSlot(VehicleRef);` in it, the numbering is the helper's (pool 3 at 1152,
case 18's Extract `$T` 1312, `tv1621`, tv2070 for the products, below 2079) and the function matches. With two dead
calls, 26 and 27 terms match too.

The logging compiler measured each form in seconds (scratch `var.py`, `scan.py`, `fine.py`: a copy of replay.cpp
compiled outside src/, the flag tests' `commute` lines read back), so only candidates went to try-func.

| form | result |
|-|-|
| element by element, probe to VehicleRef, 10 to 45 terms | pool 3 at 1184 whenever `tv1621` is reached; 36+ terms: flags right, products 14 bytes at +a48 |
| the same with 1 to 8 dead GetSlot calls | 8 calls, 12 terms: flags right, products' tv 2126 (14 bytes) |
| both loops through operator*=, probe in one local, 33 to 35 terms | numbering right, NewMatrix's loop a pointer walk (631 bytes from +3e) |
| products through `OldScale` | 683 bytes from +3e |
| `(float)` casts in the loops | no change |
| camera loop through operator*=, NewMatrix's element by element, Pad0 of 29 terms, one dead GetSlot | same bytes |

Done: the helper is gone. Case 5's loops are written out with the FAKEMATCH tag under #2781 saying what each part
stands in for. The probe stays, now 29 terms in one local and a GetSlot call.

## Measured

`link7.py --emulate-order --compare` and lnk6's drifts.py, main ac86b2465 against the branch on it:

| | main | branch |
|-|-|-|
| first .text drift | 460630 (ScaleAllForced's copy) | 4cd360 (rwD3D9RasterGetTopRaster's copy) |
| .text in place | 0x61e0f bytes (9.17%) | 0x13e0fb (29.81%) |
| drift rows | 7 | 7 (460630 gone; x3d_quat.obj's alignment row 7bb77c is back behind 4cd360's +0x10) |

## rwD3D9RasterGetTopRaster (4cd360, #2892): left

d3d9raster.c is under src/Game/RwStuff, so build.py compiles it with cl 13 (/J, the precompiled header), not
RenderWare's VC6. The same scratch method (a copy compiled outside src/, rwD3D9RasterCopyQuad's bytes against the
original's with relocated fields masked) reproduces cpy4's numbers: 578 bytes for the plain walk, 101 with a `parent`
local. The logging compiler's `colour` lines say why. In the helper form the inlined parameter is a `$T` (priority 36,
weight 30), and the CSE of `topRaster->parent` (weight 14, priority 28) is coloured in the second round. Written out,
the loop variable is a named local (weight 34, priority 48) and the CSE weighs 16 (priority 36), so it's coloured in
the first round and takes ecx. The source walk's `srcTopRaster` then gets edx and a `mov edx, ecx` (the 578 bytes are
mostly that shift). These were tried, all 578 unless noted: `for` with an empty step, a function-scope `topRaster`
declared before or after `dstTopRaster`, one `topRaster` shared by both sites (612), `register`, a pointer to the
`parent` link (551), a copy of the global first, a guarded do-while in a block, `for (;;)` with `break` (101 with a
`parent` local), `goto`, `while (1)`. Six source-site forms with the `parent`-local target were tried as well (101 to
103). No form turns the loop variable into a front-end temporary. The helper stays.

## The movie tool's tables (008cc312, 008ccff3, 008cd468): left

cl 13 lays out a unit's `.data` in definition order: a table defined at the end of Camera.cpp comes out at .data+0x8c0,
and an `extern` declaration of it at the top with the definition at the end doesn't move it (and costs
CCam::Process_DW_HeliChaseCam 4 bytes). Defined ahead of `gPlayerPedVisible`, with the 26 strings declared before it,
the table is at .data+0 and `gPlayerPedVisible` at 0x68, the original's 8cc318 and 8cc380. But the 27 symbols fail
Process_DW_HeliChaseCam (4 bytes at +430) and Process_DW_BirdyCam (529 bytes), and no backed declarations pay 27, so
the tables stay in asm/.

## Left

- 4cd360 rwD3D9RasterGetTopRaster (#2892), and the movie tool's tables (above).

## Learned

- When a forced inline's body is written out, its nodes are read with the function's IL, ahead of the `$T`s the
  inliner makes for the other inlined calls. An inline call in the written-out code (an operator, or a dead call in a
  probe) puts its body's nodes back after them.
- The logging compiler on a copy of the file outside src/ (with the file's own folder on the include path) reads a
  form's `commute` ranks in a few seconds, so a sweep can be over counts, not bytes.
