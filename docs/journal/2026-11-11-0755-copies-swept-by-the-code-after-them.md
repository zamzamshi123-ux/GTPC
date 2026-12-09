# 2026-11-11: 15 more unreferenced copies, swept by the code after them

**Done:** the run rule of #1628, applied to every still-asm game function. Each copy was compared byte for byte with the
build's objects, and tied to the file of the first `NODUPLICATES` function after it. 15 match: their bytes are only one
compiled name's, that file emits the name, no file before it in `.text` emits it, and no other asm address claims it.

**Learned:** COMDAT selection in an object separates a file's own functions from its copies
([symptoms](../decompiling.md#the-build-the-tools-and-the-toolchain-tools)), and the rule
agrees with 96% of the copies already recorded.

**Decided:** only copies whose bytes one name has. About 250 more pass every test but have bytes that several classes'
getters share. The file after them emits one of those names, but an earlier file that our sources don't cover yet could
have taken that name, so they're left. So are 70 with one-name bytes whose issue is claimed (#15, #26, #36, #62, #70,
#94 and its CPedModelInfo copies, #165, #257, #264 and the audio issues), and 91 whose following file is claimed
(ColModel.cpp, Camera.cpp, TaskJumpFall.cpp, TaskCollisionResponse.cpp, PedModelInfo.cpp and the audio files).

**Next:** the shared-bytes copies, once more of the files before them are in `src/`.
