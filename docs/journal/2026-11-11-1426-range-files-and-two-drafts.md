# Range2D.cpp and Range3D.cpp, and two drafts (gc3)

**Done:**

- `552e60`-`5530e0`, nine unreferenced functions filed under QuadTree.cpp, which #166 had left as "class unknown", are
  Android's CRange2D and CRange3D (Code/Core/Range2D.cpp and Range3D.cpp, the files between QuadTree.cpp and
  Renderer.cpp in Android's order): each one's code is what Android's source gives, and only one destructor
  (CRange2D's, a bare `ret`) and two DebugShowRanges (`ret 8` and `ret 4`, by their arguments) are defined. They match
  as new files, with the ABS macro where Android has fabsf, as the original works the ranges out with fcom and fchs.
- `CFont::SetScaleLang` (7193a0, #304): one case per language, each changing the width, with the stores after the
  switch. New symptom file.
- `CVehicleModelInfo::GetMaximumNumberOfPassengersFromNumberOfDoors` (4c89b0, #96): the back seat test written the
  positive way with two returns, an `else` round everything after the boat test, and `437 || 431`. New symptom file.

**Tried, left:** `CFont::GetCharacterSizeFromScript` (719670: seven forms of the last block, scheduling only),
`CVehicleModelInfo::CreateInstance` (4c9680: Android's if/else, its negation, declaration orders, still the two slots),
`CRadar::DisplayThisBlip` (583b40: returns in place of breaks, both polarities, 81 bytes), `ReadObjectNamesFromScript`
(486720: VC10 gives Steam's bytes from the draft as it is, `dual.py`, but cl 13's registers differ).
