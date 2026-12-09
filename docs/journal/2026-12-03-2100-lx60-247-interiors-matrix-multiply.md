# 2026-12-03: the ports' 24/7s were empty: an in-place matrix multiply (lx60, #4927)

**Report** (user): the 24/7 shops look empty in the Linux build. Shelves, products and the shopkeeper are all
missing.

**Reproduced** with a new side-by-side.py scene, `shop-247`: interior 6, gen_int1.ipl's X7_11S, with the camera at
the door. The Windows non-matching exe under wine draws the shop full. The port (i386, GL ES 2 and Vulkan) drew the
bare room: walls, posters, floor, nothing else.

**Not the data.** Traces in the interior code showed furnitur.dat loading all 218 items. The shop's 2D effect was found
and visible, and Interior_c::Init placed 61 furniture entities. But none of them ever got a model loaded or an RwObject.
The interior's matrix put its centre at (-27.4, -80.5), 25 m off the shop, so everything was furnished (and the peds
put) in empty space behind the walls.

**Cause:** Interior_c::CalcMatrix ends with `RwMatrixMultiply(&m_mat, &m_mat, entity's matrix)`, so the result is
also the first matrix. On PC, d3d9device.c hands `_rwMatrixSetMultFn` the x87 `_rwIntelx86AsmMatrixMultiply`
(x86matml.asm). It works a row at a time and reads each of matA's rows whole before it stores that row, so it can
take dst == matA. The ports set no multiply (RWMBR's bawines2 device) or NULL (d3d9device.c's GTA_PORT branch).
Either way they get bamatrix.c's C `MatrixMultiply`, which writes `dst->right.x` and then reads `matA->right.x` again
for `right.y`. Every procedural interior's matrix came out wrong: the 24/7s, the burglary houses and the offices.

**Fix** (GTA_PORT, bamatrix.c): the ports' `MatrixMultiply` works row by row like PC's asm. Each row of matA goes into
locals before that row of dst is written. The original C form stays in `#else` for the matching builds. This is a port
fix, not a GTA_FIXES one: PC's own multiply has no such bug.

**Measured:** `shop-247` on the port after the fix, on GL ES 2 and Vulkan, shows the same shelves and products as the
Windows exe's frame. `shop-247-counter`, a second view looking back at the door from inside, matches the exe's
frame too (before the fix it was a bare room). The peds are placed in the same interior frame, so they were off in
empty space too. Neither build shows a shopkeeper in these frames: the scene hook sets ped density to 0. The
before/after frames are on the PR.
