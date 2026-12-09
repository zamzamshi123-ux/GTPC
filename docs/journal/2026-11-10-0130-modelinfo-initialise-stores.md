# CModelInfo::Initialise and seven stores' constructors and destructors (#2)

**Done:** `CModelInfo::Initialise` (`4c6810`), Android's, matched at once. Its `CStore::Init` calls are written as
`m_nextItem = 0`, as `ShutDown` already does (FAKEMATCH #1348), and `SetTexDictionary` takes PC's one argument. The
first `AddAtomicModel` inlines to the constant count of 1. The destructors of the atomic, damage-atomic, lod-atomic,
weapon and clump stores (`4c5840`, `4c5860`, `4c5880`, `4c58e0`, `4c5900`) and the constructors of the atomic and
damage-atomic ones (`4c5cb0`, `4c5d10`) were already emitted by ModelInfo.cpp with the original's bytes, and are
accepted from there. ModelInfo.h gains Android's `MODELID_CAR_DOOR` to `MODELID_BODYPART_2` (374-381) as defines.

**Learned:** `try-func.py` on a tree whose last build didn't match says `the last build didn't match ... get build.py to
"matches" first`, which a script grepping for `matches` reads as a match: build first after switching branches.

**Left:** nothing of these; the chunk's other functions are as before.
