# A copy in a file's run whose only user our source has in another file: move the user

Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-14.

Family: calls

**Symptom:** an unreferenced header-inline copy sits in one file's run of copies, that file's compile never lists it,
and the one function that uses the inline is filed under another source file, though its address is in the middle of
the first file's code. `CBaseModelInfo::SetDynamicIndex`'s copy (5b32e0, `mov ax, [esp + 4] / mov [ecx + 10h], ax`) is
in FileLoader_overlay.cpp's run of `CBaseModelInfo` setters, and its only user, `CObjectData::Initialise` (5b5360), sat in
src/Game/Objects/ObjectData.cpp while the exe has it between FileLoader_overlay.cpp's `AddBuildingInstancesToWorld`
(5b51e0) and `MatchAllModelStrings` (5b57c0), where Android's FileLoader_overlay.cpp has it too. ObjectData.cpp comes
earlier in `.text`, so had the original compiled `Initialise` there its copy would be in ObjectData.cpp's run.

**Try:** move the function to the file whose code surrounds it (with the includes and `extern`s it needs), accept it
from there and drop its old row, labels and aliases. `Initialise` matched unchanged from the end of
FileLoader_overlay.cpp, and the file then emitted `SetDynamicIndex`, which matched.
