# 2026-11-14: CPedType::IsFemaleType where the original called it (solo55)

**Done.** I went through every hand-written PROSTITUTE/CIVFEMALE test left in src/Game, one function at a time, after
#2445 found the helper in SetUpConversation. I checked each against libGTASA's rows, and compiled our candidate texts
with r15c in a copy of Android's file to compare their rows. Every function still matches, and so does the full build,
Camera.cpp's pads included.
- `CIdleCam::GetLookAtPositionOnTarget` (50eae0): now `if (CPedType::IsFemaleType(pPed->GetPedType()))`. The
  original's test is one row at 3179:7, the condition's column at depth 2. Android's `||` gives its row at the `||`
  (col 48), and the helper gives col 7. The DWARF has no `bFemale` local, so the PC's `bool bFemale = ...;` is gone.
  The static's decorated name (`?7`) didn't change.
- `CTaskComplexSunbathe::CreateNextSubTask` (6399f0): now `if (CPedType::IsFemaleType(pPed->m_nPedType))`. The
  original has the load at 2750:34 and the compare at 2750:5. r15c gives exactly those for `\tif(CPedType::IsFemaleType(pPed->m_nPedType))`.
  (A member load's row is at the member's name, 23 + 6 characters into the condition.) Android's `||` gives 12 and 45.
- `CAEPedSpeechAudioEntity::GetSexFromModel` (4e4200): this one isn't IsFemaleType. The PC compares 5 first, and the
  helper tests 22 first. The original's compares are at 1901:3, a keyword's column one depth in, and its two stores share
  a line-0 row. r15c gives exactly that for a `switch` with both female types as cases and `default` storing false,
  nested one depth (1241:3 and 0:3 in Android's file). The `||` gives col 60. The switch matches on PC too, so the
  function now has it, inside an `else` that's only a guess (it changes no code).
- Already the helper, nothing to change: SetUpConversation (#2445), conversations.cpp's three
  (CPedToPlayerConversations::Update, where libGTASA's loads are 23 columns into each condition, at 1150, 1183 and 1200),
  script4.cpp and Camera.cpp:5587.

**Learned:** with the type read through a member rather than an inline getter, the helper still shows in the columns,
since the load's row is at the member's name. Where the getter is inlined, the ped's load is in Ped.h, and only the
compare's column (the condition's start, not the `||`) tells them apart.

**Tools:** `tools/line-diff.py` says `no symbol for Android's definition` for 50eae0 and 4e4200. Each one's first row
is an inlined header function (Placeable.h, ModelInfo.h), and `symbol_at` wants it in the main file. The rows were
compared by hand here, with line-diff's own `compile_unit` and `Elf`.

**Next:** nothing left of this test in src/Game. Android's hand-written copies are going to Android issues.
