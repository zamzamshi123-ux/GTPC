# 2026-11-24: FAKEMATCH tags accepted as readable, Game/Vehicles (fma)

**Done.** The maintainer's 2026-11-24 ruling (step 1, see the RenderWare entry of the same morning) for
`src/Game/Vehicles`, comments only.

Accepted (22 sites): declaration orders (Automobile.cpp, WaterLevel.cpp; #3818), orien[] set element by element
(#1640), DotProduct written out (#1985), plain locals, a block counter, an initialiser and a `while` (Bike.cpp,
Vehicle.cpp, train.cpp; #3489), a split declaration (#2443), brackets (Planes.cpp #2371, Vehicle.cpp #2881 and #1766),
m_pMat for GetMatrix() (#1162), a test in a local and `== true` (#1691), an argument order (#3487), a declaration place
and a written-out operator* (#2933, #2524), the alpha local (#2165), OneMinusAlongX (#2503), fabsf (#3464) and door.cpp's
fAngle (#2396). Vehicle.cpp's FlyingControl note now says which of its two parts is still tagged.

Kept (unreadable): the unused-local pads of Bike.cpp (#2345), Heli.cpp (#2518), Planes.cpp (#2371) and train.cpp
(#2101); FlyingControl's dead statement (#2881); WaterLevel.cpp's dead Shad1/Shad2 stores (#3489).
