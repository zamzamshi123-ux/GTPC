# CPatrolRoute's deleting destructor, TaskGoTo.cpp's copy (#20)

**Done:** CPatrolRoute's deleting destructor (66ba70, labelled `ZN12CPatrolRouteD0Ev`), which TaskGoTo.cpp already emits
as `??_GCPatrolRoute@@QAEPAXI@Z`, compares byte for byte and is accepted from there with no new source.

**Left:** the rest of #20, as before.
