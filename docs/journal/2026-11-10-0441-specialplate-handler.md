# 2026-11-10: boat.cpp's sub_6F2C00 group is cargen's

**Done:** the group of placeholders after `CBoat`'s code (#283) is cargen.h's and cargen.cpp's: `CSpecialPlateHandler::IsEmpty`
(6f2c00), `CCarGenerator::GetRot` (6f2c10), `GetX`, `GetY`, `GetZ` (6f2c50, 6f2c70, 6f2c90), `CSpecialPlateHandler::Init`
(6f2d10) and `Find` (6f2d30). All seven were already in `src/Game/Vehicles/cargen.cpp` and its header, and matched as they
were: accepted from there.

**Left:** `SetRot` (6f2c30) and `SetX`/`SetY`/`SetZ` (6f2cb0, 6f2cd0, 6f2cf0). Nothing compiled in the matching build uses
them (only `CCarGenerator::Setup`'s draft calls the three setters), so cl doesn't emit them. PC's `SetRot` is only
`rot = Radians * (256 / 2PI)`, without Android's `while (Radians < 0)` loop, so the header's copy is Android's, not this
binary's; it isn't changed here, as nothing can check it yet.

**Next:** these four go in with `Setup` once it matches (and a caller of `SetRot` turns up).
