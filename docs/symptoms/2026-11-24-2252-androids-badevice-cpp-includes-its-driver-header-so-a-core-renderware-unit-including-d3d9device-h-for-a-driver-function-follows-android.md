# Android's badevice.cpp includes its driver header, so a core RenderWare unit including d3d9device.h for a driver function follows Android

Family: tools

**Symptom:** a platform-independent RenderWare file (src/badevice.c) calls a driver function, and its declaration
sits in the core module's header (plcore/badevice.h). The driver's header pulls in d3d9.h and windows.h, so including
it in a core unit looks wrong.

**Try:** check where Android puts the driver function and what its core file includes. `_rwDeviceGetHandle` is
defined in libGTASA's driver/mbr/baintogl.cpp (its line 201) and declared in Android's driver/mbr/baintogl.h (:29).
Android's badevice.cpp includes `../driver/mbr/baintogl.h` (:8), after batextur.h and bacamera.h. PC's twin of
baintogl.h is driver/d3d9/d3d9device.h, since d3d9device.c defines the function. So rwh (#4105) moved the declaration
there (d3d9device.h:51), dropped d3d9device.c's own early prototype, and badevice.c includes d3d9device.h after
batextur.h (badevice.c:10). aud54 checked that Android's lines come from one of its own "from source" commits, not a
PC-forms wave.

On PC this pulls d3d9.h and windows.h into the core unit, as d3d9device.h includes d3d9.h itself. Android's
baintogl.h only forward-declares classes and pulls in no GL headers. That costs nothing here: badevice.c has no
count-fragile function, and the build matches. The alternative, a comment in badevice.h saying the driver defines it,
has no evidence behind it. aud54 judged the include readable and Android's pattern, so it has no tag. rwm (#4103) had
left the declaration in badevice.h because of the d3d9.h include, which is a cost, not evidence. Before ruling out a
driver header in a core unit, measure it, and look at whether Android's core file includes the driver's.
