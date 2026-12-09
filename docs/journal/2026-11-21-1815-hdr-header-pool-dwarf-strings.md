# 2026-11-21: hdr, header-pool.py checks removals against libGTASA's DWARF strings

**Done:** a `drop` row (a declaration of ours that neither Android's header nor build/dwarf-headers has) is left out
when its name is one of libGTASA's strings, as every DWARF name is. dwarf2h's headers miss some (an anonymous enum's
enumerators), so ColTriangle.h's `COLTRIANGLE_AXIS_*`, which are libGTASA's names, were listed as ours alone. Android
names them `PRINCIPAL_AXIS_*`, its own invention (gtasa-android-matching#2707). The removals go from 162 to 122.
Constructors aren't checked, as their class's name always matches.
