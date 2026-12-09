# 2026-11-24: pad, LIBCMT's 2 bytes at 8370ce by a copy of LIBCMT with mbtoupr.obj's `.text` 4-aligned (#3736)

**Job (maintainer):** the original has `cc cc` at 8370ce, between strupr.obj's code and mbtoupr.obj's. Every LIBCMT
on hand (deps' VS.NET 2002 RTM, and SP1's, which the maintainer checked) has mbtoupr.obj's `.text` 1-aligned (133
bytes), so LINK pads nothing there, and everything after it in `.text` is early: the funclets, the initialisers and
the pointers to them. lnk8 and fin ruled out every input in deps/
([lnk8](2026-11-24-0310-lnk8-link7-matching-mode-and-libcmts-two-bytes.md),
[fin](2026-11-24-0530-fin-build-py-link7-and-event-cpp-is-the-yc-unit.md)). The maintainer's direction: control
the padding for that object in link7.py's link with a copy of the member whose `.text` alignment field is raised.

**Done:**
- *`link7.crt_library`.* At every link, link7.py writes build/link7/crt/LIBCMT.LIB, deps/vc7/LIB/LIBCMT.LIB with one
  byte changed. That byte is the alignment field of `build\intel\mt_obj\mbtoupr.obj`'s `.text` section header,
  60101020 to 60301020 (`IMAGE_SCN_ALIGN_4BYTES`). LIBCMT.PDB is copied next to it, as `/DEBUG` looks for it beside
  the library (141 LNK4099 warnings without it, the same image either way). LINK gets `/LIBPATH:build/link7/crt`,
  searched ahead of LIB's folders. The objects' `/DEFAULTLIB:LIBCMT.LIB` still names it, so the library order and
  LIBCMT's own search stay as they were.
- I chose a copy of the library over the member passed as an object, for the search order. A command-line object
  loads with the objects, ahead of every library member, not between strupr.obj and KERNEL32's thunks.
- Every link of link7.py uses it: `--matching`, `build.py --link7` (through `link7.link`), `--nonmatching` and the
  IDE projects' `--compiled`. Documented in link7.py (`CRT_ALIGNED`) and in docs/decompiling.md#linking-with-link-70 as
  a stand-in for the original's build of LIBCMT. If that library ever turns up, it replaces the copy.

**Which alignment:** 8370d0 is 16-aligned, so 2, 4, 8 and 16 all give the original's image. 4 is the maintainer's
first choice, and the image can't tell them apart.

**Measured** (`link7.py --emulate-order --emulate-copies --compare` on dbc567ae3):

| | deps' LIBCMT | the copy |
|-|-|-|
| `.text` in place after the passes | 97.93%, first out at 8370d0 (148-mbtoupr.obj) | 100.00% |
| bytes equal, `.text` / `.rdata` / `.data` | 96.69% / 98.49% / 99.96% | 99.54% / 99.69% / 100.00% |
| whole file, bytes differing, `.text` / `.rdata` / `.data` | 0x21563 / 0xe90 / 0x706 | 0x1c47 / 0x5 / 0x14 |
| drift points by name | MD5Init +0, c8cdbc -4, `trapDisplay` +0x18, `d3dxtok_vs` +0x10, `__rxD3D9VertexShaderConstants` +0 | the same |

The drift-point list compares names both maps have. ld's map names LIBCMT's members by their placed names, so
`__mbctoupper` was never in it: the .text drift showed only in section_drift. Every byte still differing in the whole
file is a pointer into `.bss` at c09xxx (7) or at c8cxxx-c9bxxx, the event.cpp `.bss` shift that #4053 removes. None
of them points into `.text`.

`link7.py --matching` and `build.py --link-only --link7` still end in `doesn't match`, for the function order
(#3750). In both exes, 8370c0-837170 is the original's byte for byte: strupr.obj's tail, `cc cc`, mbtoupr.obj and
the two thunks.

**Learned:** a section's alignment is one field of its section header. Raising it in an archive member changes no
size, so the archive's linker members, symbol offsets and member offsets stay valid with nothing else rewritten.

**Gates:** see the pull request.
