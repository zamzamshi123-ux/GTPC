# script10.cpp's CTaskSimpleSetCharDecisionMaker and CTaskComplexClimb inlines

The two task classes' inline members at 46a470-46a6e0 and 46aef0 are emitted by script10.cpp (`new
CTaskSimpleSetCharDecisionMaker` and `new CTaskComplexClimb` in its command handlers), though config/functions.csv lists
them under Object.cpp and script5.cpp. Accepted from script10.cpp in the order the vtable check needs: each GetTaskType,
a link, each Clone, the destructors, a link, then the constructors. The two constructors are in config/rewritten.csv as
moved and config/steam.csv pairs them for certain, but SecuROM's copy of them is cl's bytes, so they match outright and
`--dual` sends them to `--accept`.

Left: `~CTaskSimpleSetCharDecisionMaker` at 46af10 is a bare `jmp` to `~CTaskSimple`, with no vtable store, where
script10.cpp's copy stores the vtable first, so it's some other file's copy.
