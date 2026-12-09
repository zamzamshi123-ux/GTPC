# 2026-11-18: hd56, `.rdata`'s leftovers placed (#2746)

**Done:**
- Nine more RenderWare files have their RCS id (hd47's next). Five have their `.rdata` row moved back to the id's
  address, as the row was their own section's (d3d9vertexdeclaration.c, D3D9pipe.c, d3d92drend.c, rwstring.c,
  nodeD3D9SubmitNoLight.c; their labels of `config/labels/` now count from the id's row); four get a row of their own
  for the id ahead of the row they had, which was a COMDAT constant's (`__real@...`: rtquat.c, bamatrix.c,
  palquant.c, baresamp.c).
- `data-rows.py rdata` placed 28 sections (on main after hd57's #3309 and hd58's #3313): the EH tables of eight dual
  functions (41c760, 444530, 445c30, 45cea0, 4650f0, 46af50, 470150, 49ca50) and of 6513a0, fifteen game files' own
  sections (AEScriptAudioEntity, Building, carai, replay, script4, script9, script13, Physical, MenuSystem, Interior,
  Object, CustomCarEnvMapPipeline, specialfx, streaming, TaskCarUtils) and the sections of four RenderWare files that
  had their id already (rpuvanim.c, batextur.c, d3d9convrt.c, baworobj.c).
- `data-rows.py` takes dual and equivalent functions' tables (they're placed in every build, `build.read_placed`). `build.ready_object` skips a table's row in a link that
  leaves its function out (make-patch.py's trials), whose padding keeps the room.
- `git ls-files asm/` 551 to 519 (on main after #3313); `asm/rdata` 230,574 bytes of text to 210,388, 140 files to
  108; data-coverage.py's `.rdata` in asm is 0x668a bytes after.

**Learned:**
- A row moved to the id only works where it's the file's own section: rtquat.c's and the others' first rows are
  `__real@` COMDATs, which the move left unplaced (zeros where they were). d3d9vertexshaderutils.c's
  `D3D9IdentityMatrix` comes out at +0x58 after the id, where the exe has it 16-aligned at +0x60, so its id stays
  asm; stdkey.c's four ids aren't next to its `.rdata` row (874e64), so moving that row can't reach them.
- What `.rdata` still has in asm: strings no object defines (0x419a: the animation names' and the like, most likely
  needing the `.data` tables that point at them defined first), the dump's IAT and the delay-load names (imports.py, #3304), the
  Windows Media Format SDK's GUIDs and `g_wszWM*` strings (85f440-86010c), rpmatfx.c's own section (a real draft) and
  CollisionPlugin.cpp's one EH table.

**Next:** the WMF data needs the Windows Media Format 9 Series SDK's `wmvcore.lib` and headers, which deps/ hasn't.
