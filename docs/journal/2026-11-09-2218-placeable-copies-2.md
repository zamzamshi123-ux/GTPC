# Game/Core/Placeable.cpp copies other files emit, part 2 (#16)

**Done:** `CPlaceable::GetRight` (41cc70, from Camera.cpp) and `CPlaceable::GetHeading` (441db0, from gamelogic.cpp),
inline copies that compare byte for byte with what those files already emit, recorded there with no new source.

**Learned:** the asm's `public` label has the Android name where functions.csv has a placeholder, and pairing by it
found these and 37 more across other chunks (symptoms, `labels-c-plus-plus-filt-cant-read`).

**Left:** the rest of #16, as before.
