# 2026-11-06: CModelInfoAccelerator

**Done:** all 12 functions of `Game/ModelInfo/ModelInfoAccel.cpp` (#97) match, from Android's source, each at the first try.
`src/Game/Core/FileMgr.h` is #406's copy with `OpenFileForWriting`, `Read` and `Write` added.

**Learned:** `new uint16[n]` and `delete[]` call the scalar operators here (see `docs/symptoms/`). On PC `GetEntry` and `End`
are empty (`ret 0Ch` and `ret 4`) and nothing calls any of the class's functions, so the accelerator looks unused in this
build. `GetModelInfoIdFile` and `EndOfLoadPhase` test the file id with `> 0` where Android has `!= 0`, and the first reads
`m_bFileFound` back rather than testing the id again. The file is read with `CFileMgr::Read` (Android's `ReadBytes`), in bytes.

**Decided:** the empty bodies stay empty, with a comment saying what Android's do.

**Next:** more chunks.
