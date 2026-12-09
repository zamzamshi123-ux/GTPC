# VC6 weighs a block by its loop depth times the ranges it references, and once the block's code is fixed only three kinds of change keep the bytes

Family: locals

**Symptom:** a VC6 function's code is right but two ranges take each other's registers, and the range that should win
is some points short of priority. Writing the plain text in another order moves nothing. RwD3D9RasterStreamReadDDS's
DXT1 scan (81f360, #3039, main's d3d9dxttex.c:1373-1403) is the case: raster's range has 128 where it needs 161 or
more against the two size webs (160 each), and a tie goes to the higher order (raster 670 against 859 and 878). Main
copies the height test into the width<4 arm and reaches its bodies through labels (the tag at d3d9dxttex.c:1380).

**Try:** count what each block references, then look only for changes VC6 undoes after colouring. dxt (round 8,
2026-11-27, no PR; zsrv's scratch `fm/dxt/d`: pr.sh prints the priorities, bd.sh diffs raster's per-block share,
blk.py lists the ranges each block uses) measured:

- **The weight.** A block's weight is the loop factor times n, where n is the number of ranges the block
  *references* (its uses lines), as v6d had it
  ([11-26-1001](2026-11-26-1001-vc6-a-named-copy-of-a-value-changed-in-place-moves-colour-priorities-the-x87-home-is-a-stack-slot-decision-and-locals-have-scheduler-node-costs.md)).
  So raster's share of a block grows with the number of *other* ranges that block uses. Each range added to b176 (the
  lock and the width test) gives raster +8, each removed from b177 or b178 (the width arms) +2, and each added to b179
  (the height test) +4. v6s's breakdown has raster's head and plain differing only there: b177 +36 against -12, b178
  0 against -10, b179 +28 against +12.
- **Why the scan has no plain form.** The head's code is plain's. The copied test is cross-jumped back into the height
  test *after* colouring, and arm A ends in the same jump in both. So the only colouring-time difference is a
  `raster->height` compare in arm A that branches to the later test's shared bodies, which C can only write with a
  goto. An `if` inside arm A owns its own bodies. Separate bodies let VC6 thread fullBlocks's known FALSE and duplicate
  the loops (882 lines, though raster reaches 170 there). Reads of raster's fields in arm A (`blockWidth =
  raster->width`, `width / 4`) are charged to the CSE temporary tv1669, not to raster. 47 orders of the four arms'
  statements give 129/130 or 281/282 lines, ternaries 253 and 341, and a `do {} while (0)` round the arms changes no
  loop weight.
- **The levers that keep the bytes.** `RwRasterUnlock(raster)` written in both read-path arms (the FOURCC one and the
  other, after each read's NULL test, main's d3d9dxttex.c:1328-1351), which VC6 cross-jumps back into one call: 0
  lines with the head, and the second unlock sits in a block of its own (n=1, loop 4), so raster gets +8 to 136. It's
  the same shape as the class O unlock in both scan loops (main's d3d9dxttex.c:1435). `numBlocks = 1` before the width
  test with `numBlocks *= raster->width / 4` in arm B gives +12 (b176's n 8 to 9, b177's 6 to 4), but moves the store
  ahead of the `jge`: 2 lines off. Both together give 148, 13 short.

**The rule.** When a colouring gap needs references in a block whose code is fixed, only three changes keep the bytes:
a statement written twice that cross-jumping merges after colouring, one statement that VC6 tail-duplicates into its
predecessors after colouring, and reads that CSE turns into a temporary (charged to the temporary, not the pointer).
Before sweeping, list the exe's join points and ask which statements there a person would write twice. #3039 stays
open.

Also seen: `RwUInt32 h = raster->height >> (RwUInt8)i;` with `levelHeight = h;` (main has `levelHeight = raster->height
>> (RwUInt8)i;` at d3d9dxttex.c:1272) is w's twin and gives the same bytes and priorities. It removes no tag, so it
wasn't landed.

**Update (dx2, #4227, 2026-11-27):** the second kind closed #3039. The exe has one epilogue per final arm of the alpha
and format tests, so `return raster;` written in each of the six arms adds a use per block and VC6's tail duplication
gives the same code: raster 174 against the size webs' 160, with the plain DXT1 scan
([11-27-0612](2026-11-27-0612-vc6-copies-the-epilogue-into-each-final-arm-so-returning-a-pointer-in-every-arm-adds-a-colouring-use-per-block-with-the-same-code.md)).
