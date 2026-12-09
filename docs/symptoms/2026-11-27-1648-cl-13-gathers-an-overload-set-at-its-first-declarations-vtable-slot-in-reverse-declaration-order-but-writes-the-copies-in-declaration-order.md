# cl 13 gathers an overload set at its first declaration's vtable slot, in reverse declaration order, but writes the copies in declaration order

Family: classes

**Symptom:** a class's in-class virtual copies come out in another order than the original's, and putting the
declarations in the vtable's slot order (the usual reading of a PC vtable) doesn't fix it. CVehicle's door overloads
are slots 29-38 in `_ZTV8CVehicle`: `GetDooorAngleOpenRatio(uint32)` 29, `(eDoors)` 30, `IsDoorReady(uint32)` 31,
`(eDoors)` 32 ... `IsDoorMissing(uint32)` 37, `(eDoors)` 38, alternating, while libGTASA's DWARF declares them as two
runs, the five `eDoors` ones (libGTASA's Vehicle.h:517-521) then the five `uint32` ones (:523-527), and the original's
copies of their in-class bodies follow those runs.

**Try:** declare them in the DWARF's order. decompiling.md's row on overloaded virtuals
([Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes):
"`cl` puts the two in the reverse of their declared order") was seen on adjacent pairs; sml (#4267) and aud111 (#3750
7223390331) found the rule for overloads apart, on the real cl 13 (`fm/aud111/t/ov1-3.cpp`, out-of-line constructor
and destructor):

```cpp
struct A {                      // ov1
    A(); virtual ~A();
    virtual int f(E) { return 1; }
    virtual int g(E) { return 2; }
    virtual int h(E) { return 3; }
    virtual int f(unsigned) { return 4; }
    virtual int g(unsigned) { return 5; }
    virtual int x() { return 6; }
    virtual int h(unsigned) { return 7; }
};
```

| test | declared | vtable | copies written |
|-|-|-|-|
| ov1 | f(E) g(E) h(E) f(u) g(u) x() h(u) | f(u) f(E) g(u) g(E) h(u) h(E) x | f(E) g(E) h(E) f(u) ... (declaration order) |
| ov2 | f(E) f(u) g(E) g(u) h(E) x() h(u) | the same as ov1 | |
| ov3 | f(char) y() f(short) z() f(long) | f(long) f(short) f(char) y z | |

- **The whole set takes the slot of its first declaration**, wherever the later ones are declared (ov1 and ov2 give
  one vtable; ov3's `f(long)` comes ahead of `y`, declared before it).
- **Inside the slot, the set is in reverse declaration order**, for sets of three too (ov3).
- **The copies of the in-class bodies come out in declaration order**, as any in-class virtual's do after the anchor.

So a vtable alone can't tell ov1's declarations from ov2's, but the original's copy order can, and the DWARF says which.
CVehicle's two runs give exactly the original's slots 29-38 (aud111). Main's Vehicle.h:357-366 has them that way since
#4267, with the comment at :334-336.

#4267 (sml) moved declarations inside their own classes in 8 headers, all to libGTASA's DWARF lines (armv7 and arm64
agree child for child): CBike's virtuals (libGTASA's Bike.h:120-198, both door-overload runs at :165-168 and
:170-173), CVehicle's door runs and FlagToDestroyWhenNextProcessed (libGTASA's :645, CEntity's slot 21), CAutomobile's
GetNumContactWheels and GetHeightAboveRoad (libGTASA's :180, :194), CDoor, CCollisionData, CColTrianglePlane,
CTaskSimpleDuck::PassiveControlDuck (libGTASA's TaskSecondary.h:584) and class CPathNode ahead of CCarPathLink (libGTASA's pathfind.h:263 and :343; ours at pathfind.h:106 and :168). aud111
checked that no slot moved: 704 objects' `??_7` relocations slot by slot, 0 differ; 583 LINK 7 vtables against the
original's `.rdata`, 582 equal and the last read running past its vtable's end into the next datum, the same on both
sides. On 37fee43c1 → dee132d54: seq3 557 → 538 (Bike 7 → 1, Automobile 11 → 6, Vehicle 8 → 5, Collision 10 → 7),
pairreg 13 fixed and 0 reversed, own 18 = 18, `.text` in place 0x3ebfbb → 0x3ec33f, objects at the original's address
749 → 750, cwprobe's maps identical. Copies now at the original's address: PassiveControlDuck 61c3c0,
CBike::GetNumContactWheels 6b58a0, CVehicle::FlagToDestroyWhenNextProcessed 6a6290.

Left (sml's leads): CVehicle::GetHeightAboveRoad is the last copy of CVehicle's group in the original (6d63f0), the
place of an out-of-class body under cp4's v13, though libGTASA has it in class; Bmx's FindWheelWidth and BlowUpCar come
in a later pass though they call nothing; TaskPartner's four GetTaskType copies are at their header slots, so
something used them directly (the maintainer's rst opened #4269 at 16:20Z for a FAKEMATCH direct use; not on main yet).
