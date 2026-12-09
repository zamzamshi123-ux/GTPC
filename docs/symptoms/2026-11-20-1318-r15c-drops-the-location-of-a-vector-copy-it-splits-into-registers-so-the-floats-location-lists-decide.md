# r15c drops the location of a vector copy it splits into registers, so the floats' location lists decide

Family: locals

**Symptom:** a 2D direction is either a vector copy (`Dir = DirF; Dir.x /= Length2; ...`) or two float locals
(Android's `NewDirX`/`NewDirY`), and libGTASA's DWARF has the vector with no location at all. That looks like an
unused or folded variable, and gives nothing to choose the form by.

**Try:** compare the location lists of the other locals instead. r15c splits such a copy into registers and drops
the vector's location, so the copy shows as `[no location]` whichever form was written. In
`CCarCtrl::GenerateOneRandomCar` (430050, lnm3 #3585) libGTASA's `Dir` has no location, and its `NewDirX` (d9, 3
ranges) and `NewDirY` (d10, 3 ranges) have lists. Both forms, spliced into Android's file, give libGTASA's code. PC's
form (DirF the 3D vector, Dir its 2D unit copy with `Dir.x = 1.0f` in the zero arm) also gives the location lists of
Dir, DirF, NewDirX and NewDirY. Android's own form (`NewDirX = 1.0f; NewDirY = Dir.y;`) doesn't: the floats come out as
a const 1.0 and d11/d9, 6 ranges. So PC's 2D-copy form is libGTASA's:

```cpp
Dir = DirF;
Length2 = CMaths::Sqrt(Dir.x * Dir.x + Dir.y * Dir.y);
if (Length2 == 0.0f)
{
    Dir.x = 1.0f;
}
else
{
    Dir.x /= Length2;
    Dir.y /= Length2;
}
```

So a vector local with no location is not evidence that it was unused or absent, when a copy of it in registers
explains the code. The names' swap in the same function is
[the declaration rule](2026-11-20-1318-under-r15c-a-locals-stack-slot-follows-its-declaration-so-a-name-swap-needs-the-declarations-swapped-too.md).
