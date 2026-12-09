# 2026-11-06: AECutsceneTrackManager

**Done:** #116's ten `CAECutsceneTrackManager` functions, from Android's `Code/Audio/AECutsceneTrackManager.cpp`, in
`src/Game/Audio/AECutsceneTrackManager.cpp` with `AECutsceneTrackManager.h`, a partial `AEStreamingChannel.h` (the stream
statuses) and more of `AEAudioHardware.h`. The placeholders `sub_4dbf60` and `sub_4dc0e0` are `CheckForPause` and
`PreloadCutsceneTrack`. `sub_4DC150` and `sub_4DC170` are left in asm.

**Learned:**

- PC's `PreloadCutsceneTrack` only sets the request and waits on `Service`. It has none of Android's `SetPostLoadingTimer`,
  `StopTrack`, `AEAudioHardware.Service` before the loop, or `OS_ThreadSleep`.
- `Service` keeps the previous play time in a function static that starts at -1 (`8ae588`, right after the object). Android has
  `OldPlayTime` as an unused local.
- `gBeatTrackLookup`'s fifth entry is 177 on PC, where Android has 178. The asm labels the array `beatsStreamIDs` and the
  object `CAECutsceneTrackManager`. The name check let the first one through.
- Two of Android's switches only match as `if` chains (`docs/symptoms/2026-11-06-2312-...`, FAKEMATCH #532).

**Decided:** `sub_4DC150` and `sub_4DC170` both compare two 16-byte blocks with `repe cmpsd` and return whether they're
equal. They look like the Windows SDK's GUID compare inlines (`IsEqualGUID`, `operator==`), which aren't in Android
and so have no name we can give them. They're left in asm.

**Next:** #532. The two GUID compares wait on whatever includes the DirectX headers' inlines.
