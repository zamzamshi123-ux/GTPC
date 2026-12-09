# 2026-11-11: 26 unreferenced copies tied to the code after them, and CVector's constructor at 404350

**Done:** of the 63 copies part 3 left with no emitter within 0x400 bytes, 25 match from the file whose code follows their
run of copies, and `404350` matches as `CVector::CVector()` from IplStore.cpp. lights.cpp's record of that name at
`735fc0` is gone, and `735fc0` is back in asm.

**Learned:** a file's copies come before its code, so the code after a copy says whose it is
([symptoms](../decompiling.md#the-build-the-tools-and-the-toolchain-tools)).

**Decided:** `404350` is `CVector()` because its callers construct 12-byte `CVector` arrays with it. `735fc0` has the same
bytes, no callers and no class to go by, so it stays in asm under its placeholder. Copies whose following code is
claimed were left: ColModel.cpp (#14), Camera.cpp (#26), TaskJumpFall.cpp (#261) and AERadioTrackManager.cpp (audio).

**Next:** the 29 others: none has an emitter in the file whose code follows them. They wait for that file's source to
use them.
