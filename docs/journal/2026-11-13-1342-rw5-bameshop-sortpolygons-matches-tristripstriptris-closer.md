# 2026-11-13: rw5, bameshop.c: SortPolygons matches; TriStripStripTris from 63 instructions off (masked) to 52

Task: what rw4 didn't reach in bameshop.c. Claimed on #346 (these two only).

**Done**
- `SortPolygons` (759640, 336 bytes) matches and is accepted, after several passes as a draft with two registers
  swapped. The pixel format is tested with an if chain that reads the raster's format each time, where Android has a
  switch. The asm shows it: each raster is kept in a register of its own past the format's load
  (`mov edi, [edx]; mov dl, [edi+23h]`), which takes the zero's register, and one read of the format reuses the
  texture's register instead. No FAKEMATCH tag; it differs from Android's text there, and where PC compares the
  triangles' indices (docs/symptoms/2026-11-13-1342-vc6-a-loaded-pointer-in-the-zeros-register-*).
- `TriStripStripTris` (759790, 2304 bytes) stays a draft: 63 instructions off with registers masked to 52, 205
  unmasked to 105, with the original's frame (0x4c). Four things read off the original, all different from Android's
  text and listed in its comment: bestSize is what each pass zeroes at its top (the slot the size tests read; the
  earlier notes took it for bestOffset, which has another slot), the first attempt's offset is `cacheOffset % 3`,
  the first edge's test is `currentAttempt < 4`, and its count is tested `> 0` in each arm.

**Learned**
- A slot's meaning is settled by its later reads, not by where it is first written: `[esp+24h]` zeroed at the loop's
  top is compared with trisUsed further down, so it is bestSize.
- Three cases that share one division in the original each have the division in the source, the first one too.

**Left**
- TriStripStripTris: the zero the original keeps in ecx from the bestSize store to the first edge count (it compares
  with it and uses it as that count's second term), and currentAttempt worked out in ebp and stored once. An if/else
  for the ?: gives the second and loses the zero altogether; bestOffset left unset in the third arm of the edge tests
  gives a zero register (esi) and the compares, but stores bestOffset and keeps a 3 in ebp. The allocator's log has
  the constant's first-pass range at priority -479, so the original's zero is one of the later passes' short ranges.

**Next**
- d3d9vertexdeclaration.c's tangent instancer, palquant.c, bamatrix.c, bacamera.c.
