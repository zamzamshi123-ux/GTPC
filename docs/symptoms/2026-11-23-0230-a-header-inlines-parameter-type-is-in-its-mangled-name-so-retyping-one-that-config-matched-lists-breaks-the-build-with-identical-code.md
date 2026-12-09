# A header inline's parameter type is in its mangled name, so retyping one that config/matched lists breaks the build with identical code

Family: tools

**Symptom:** you give a header inline the parameter type that libGTASA's DWARF has, such as an enum for an `int`, and
the code doesn't change. Even so, build.py and try-func fail and say the function "isn't in" a unit that compiles fine.

**Try:** look for the inline's row under `config/matched/`. cl 13 writes an out-of-line COMDAT copy of a header inline
into some object, and the matched row names that copy by its mangled name. The parameter types are part of the mangled
name, so a retyped inline is a different symbol and the row no longer finds it. lds15 (#3870) renamed
VehicleModelInfo.h's `eVehicleType` to the DWARF's `VehicleType` (VehicleModelInfo.h:19-20, DWARF
VehicleModelInfo.h:104). The rename was free, as no matched symbol has the enum in its name. lds15 couldn't also give
`SetVehicleClass` its DWARF parameter type `VehicleType`. `config/matched/Game/Core/FileLoader_overlay.csv:24` holds
5b34b0 as `?SetVehicleClass@CVehicleModelInfo@@QAEXH@Z` (`H` is `int`), and an enum parameter mangles as
`W4VehicleType@@`. So `void SetVehicleClass(int32 type)` stays (VehicleModelInfo.h:366) until the maintainer renames the
row in the same change. Agents don't edit config/matched by hand.

The same goes for a pointer against a reference, a pointee's `const`, and a typedef that resolves to another type. A
typedef that resolves to the same type (`int32` for `int`) and a parameter's name don't change the mangled name.
