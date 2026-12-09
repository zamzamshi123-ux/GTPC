# 2026-11-07: Drafts that already matched

**Done:** eight drafts came up clean in a scan of all 349 `nonmatching` rows with `try-func.py --draft`, and all eight are accepted:
`CAtomicModelInfo::SetAtomic`, `PlayLoadedDialogue`, `PlayLoadedMissionAudio`, `CPool<CColModel>::Delete`, `CCam::Process_FlyBy`,
`BoneNode_c::Limit`, `rwSetHierarchyRoot` and `FreeWrapper`. The comments saying some of these differed were out of date.

The label on 4ebf60 is now `GetMissionAudioLoadingStatus`'s decorated name, in `config/labels/` and in the asm of `PlayLoadedMissionAudio`
until that went. `config/functions.csv` still has `CAudioManager__isWavLoaded`, which only shows in `try-func.py`'s output.

**Learned:** five of the eight only matched as the `--draft` compile had something the matching one didn't, so that had to leave its
`#ifdef` while staying a draft: [symptoms](../decompiling.md#the-build-the-tools-and-the-toolchain-tools).

**Decided:** `FindSplinePathPositionFloat`, `EulerToQuat`, `CColModel::operator delete`, `_rwFramePurgeClone`, `RwEngineInit`,
`CorePluginAttach` and `MallocWrapper` are out of their `#ifdef`s but still drafts, so none is linked in the matching build, and each
keeps its comment on what differs.
