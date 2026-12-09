# LIBCMT's pull order says which C runtime names the game spelled the old way, and that libcpmt came first

Family: tools

**Symptom:** under `tools/link7.py`, LIBCMT's members come in another order than the original's, with members the
original doesn't have (LIBCMT's `new.obj` and `lldiv.obj`) and some far earlier than the original's
(`strnicmp.obj`, `strlwr.obj`, `getcwd.obj`, `chdir.obj`, `strupr.obj`, `stricmp.obj`). LINK searches each library
for the names still unresolved in the order they were first referenced (objects in command-line order, each in its
symbol table's order), and searches OLDNAMES.lib after LIBCMT: a call spelled `strnicmp` asks for `_strnicmp`, which
only OLDNAMES's alias turns into LIBCMT's `__strnicmp`, so its member comes in LIBCMT's second pass, at the end. The
original's `strnicmp.obj`, `strlwr.obj`, `getcwd.obj`, `chdir.obj` and `strupr.obj` are all in that last run, so no
object of the original called `_strnicmp`, `_strlwr`, `_getcwd`, `_chdir` or `_strupr` directly; its `stricmp.obj`
comes after `_ctype.obj`, which VehicleModelInfo.cpp's `isdigit` (in AddVehicleRemapTxd, after SetAnimFile) pulls,
so nothing before it called `_stricmp` directly either, CGeneral::faststricmp (PedModelInfo.cpp, 174th) included.
And 821195-8212f0 is LIBCPMT's `newaop.obj`, `newop.obj`, `string.obj` and `nomemory.obj`, ahead of LIBCMT's first
member: libcpmt was searched before LIBCMT, so the first object's `/DEFAULTLIB` (Building.cpp's) named libcpmt
first, which cl writes for a C++ header's `#pragma comment(lib)` ahead of `/MT`'s LIBCMT.

**Try:** read `/VERBOSE`'s `Found`/`Loaded` lines for LIBCMT against the original's member order: a member the
original has late was asked for only through OLDNAMES, so use the old spelling (`stricmp`, `strnicmp`, `strlwr`,
`strupr`, `getcwd`, `chdir`) in every object before the original's first direct reference; a library's member coming
before LIBCMT's first says that library was the first default library. A 64-bit division that config/aliases joined
to `__aulldiv` (`__alldiv,_div64`) is an unsigned one in the source (AEWMADecoder.cpp's duration). LIBCMT went from
218 of 216 members, 195 in order, to 215 of 215, 210 in order (214 once D3DX's strings no longer pull its shader members early, #3843).

**And `_stricmp` from AnimManager.cpp (lib3, #3752):** the original's `stricmp.obj` (8229b6) is between `_ctype.obj`
(8226d6, VehicleModelInfo's `isdigit`) and `memmove.obj` (822a20, UserTracks.cpp's copy of `char_traits<char>::move`,
at 4f2f40 in the original too, ahead of its `_stricmp` callers). So an object between VehicleModelInfo.cpp and
UserTracks.cpp asked for `__stricmp` itself. From VehicleModelInfo.cpp up to UserTracks.cpp, four objects ask for a stricmp at all.
PedModelInfo.cpp and RpAnimBlendClump.cpp do it through CGeneral::faststricmp, General.h's inline, which the early
objects need spelled `stricmp`. VehicleModelInfo.cpp calls it in SetAnimFile, ahead of its `isdigit`. The fourth is
AnimManager.cpp, whose GetAnimationBlock and GetFirstAssocGroup call it directly (`strcasecmp` in Android's, not
faststricmp). So AnimManager spelled it `_stricmp`, and with that LIBCMT's 215 members all come in the original's order.
