# CHeli's bigger functions

`#277`, the functions the first pass left. BlowUpCar, UpdateHelis, GenerateHeli, SendDownSwat and PreRender match, with funclets
where they have them. ProcessFlyingCarStuff and ProcessControl are drafts. ProcessControlInputs and SearchLightCone weren't
tried.

Android's Heli.cpp is close to PC's, and most of the work was orders it has changed: models tested in another order, `Min` and
`Max` with the constant first, `?:` where PC has an `if`. PC keeps a loop Android lost in GenerateHeli (the slot search over
`pHelis`, whose result nothing uses), and in ProcessControl the horn toggle has no status test and the wanted level switch
has case 0 to 2 and no default, as its jump table shows.

ProcessFlyingCarStuff is 2 bytes short with the `fstp st(1)` symptom CBirds::Render has, so a fix for one is likely to fix the
other. ProcessControl differs through where its zero lives (docs/symptoms).

Next: ProcessControlInputs, which needs PC's keyboard and mouse paths written from the asm, as Android's has HID code, and
SearchLightCone.
