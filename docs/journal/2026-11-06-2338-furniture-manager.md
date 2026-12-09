# FurnitureManager.cpp (#188)

**Done:** ten of the chunk's functions match from Android's `FurnitureManager.cpp`: `FurnitureSubGroup_c::GetFurniture` and
`GetRandomId`, `FurnitureGroup_c::Init`, `Exit` (`sub_5910B0`), `AddSubGroup` (`sub_5910e0`), `GetFurniture` and
`GetRandomId` (`sub_591170`), and `FurnitureManager_c::Exit`, `GetFurniture` and `GetRandomId`. PC differs from Android's text in
three places only: `rating == -1` (Android 255), `refId > -1` (Android `>= 0`), and the rating tests written with `rating` on
the left.

**Learned:** the constructor and destructor labels in this run belong to other classes (new symptom), and they're all
compiler-generated for the file's three class globals. All ten matched while the globals were defined, but defining them
breaks the link (#548), so they and the four `loadingscreen.cpp` (#187) placeholders before them, which are the same kind,
stay in asm. Their labels were renamed anyway, so the name check will pass once the globals can be defined.

**Next:** when `.text$yc`/`.text$yd` can be placed, define `g_furnitureMan`, `g_subGroupStore` and `g_furnitureStore` and
accept `590de0` to `590ed0`, `591260` and `5912e0` with their funclets.
