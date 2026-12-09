# 2026-11-07: AESmoothFadeThread

**Done:** #130, from Android's `Code/Audio/AESmoothFadeThread.cpp`, in `src/Game/Audio/AESmoothFadeThread.cpp` with its
header. Nine match: `Start`, `Stop` (`dummy_4EEA30`), `WaitForExit` (`dummy_4EEA40`), `CancelFade` (`sub_4eea50`),
`CMaths::Eq` (`dummy_4EEA80`, the out-of-line copy), `SetBufferVolume` (`sub_4eec80`), `Service`, `SmoothFadeProc` and
`Initialise`. `RequestFade` is a draft.

**Learned:**

- PC's version is DirectSound's, not Android's OpenAL one: what Android calls an `OALSource` is used through
  `IDirectSoundBuffer`'s vtable (`GetStatus` +0x24, `GetVolume` +0x18, `SetVolume` +0x3c, `Stop` +0x48, `AddRef`,
  `Release`), so the header uses that interface from the PSDK's `prerelease/dsound.h`. Volumes are hundredths of a decibel
  (`* 0.01f` read, `* 100.0f` written).
- The thread is real here: `Initialise` creates it suspended (`CreateThread`, its id at +4, a field Android lacks) and
  clears `m_bSmoothFadesDisabled`; `Start` resumes it; `SmoothFadeProc` is `__cdecl` and sleeps 1 ms.
- `RequestFade`'s default durations depend on `DSBSTATUS_LOCHARDWARE`: 20 ms in hardware, else 30 (-1) or 28 (-2). It
  returns `foundSlot` at the end, rather than `false` early.
- `Service` matches only with `CMaths::Pow` and `CMaths::Log10` (symptom file of the same time).
- `004EEF20`..`004EF1A0` (26 functions) are CAESound's: their offsets fit Android's `CAESound` (`GetSoundID` at +2,
  `GetRollOffFactor` +0x18, ..., `SetLength` +0x70, `operator=` re-registering `m_pPhysicalEntity`, and the reference
  clean-up at `4ef1a0`), and they run into `CAESound::StopSound` at `4ef1c0`, `AESoundManager.cpp`'s first. They were
  left for that file's chunk.

**Decided:** `RequestFade` is a draft: three instructions in another order, cl putting the `fstp` of `volDiff` straight
after the switch's first compare. No order of the five stores, a chained assignment or the switch first changed it.

**Next:** `RequestFade`'s store schedule; CAESound's functions with `AESoundManager.cpp`.
