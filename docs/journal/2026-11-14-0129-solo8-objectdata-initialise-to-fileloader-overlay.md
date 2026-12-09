# 2026-11-14: solo8, CObjectData::Initialise is FileLoader_overlay.cpp's

**Done:** `CObjectData::Initialise` (5b5360) moved from ObjectData.cpp to the end of FileLoader_overlay.cpp, with
`fxManager.h` among its includes and `extern float gravity;`; it matches there unchanged, and the file now emits
`CBaseModelInfo::SetDynamicIndex` (5b32e0), which matches. ObjectData.cpp lost the includes and aliases only
`Initialise` used; `SetObjectData` and its copies are unchanged.

**Learned:** the exe has `Initialise` inside FileLoader_overlay.cpp's code, as Android's source does, and
`SetDynamicIndex`'s copy in that file's run says the original compiled it there
([symptom](../symptoms/2026-11-14-0129-a-copy-whose-only-user-sits-in-another-files-code.md)).

**Next:** `config/functions.csv` still files 5b5360 under ObjectData.cpp and 5b32e0 under ColAccel.cpp; both are
FileLoader_overlay.cpp's.
