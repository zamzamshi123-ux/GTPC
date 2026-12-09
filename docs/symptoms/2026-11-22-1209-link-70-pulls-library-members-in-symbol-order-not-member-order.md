# LINK 7.0 pulls library members by its unresolved names, not by the archive's member order

Family: tools

**Symptom:** RenderWare's members come out of `tools/link7.py`'s link in another order than the original's (rwcore's
`bapipe`, `baresour`, `batkreg`, `baerr` after `babinfrm` in the original; `batkreg`, `baresour`, `bapipe`, ...,
`baerr` in ours), and reordering the archive's members looks like the way to fix it. It isn't: rwcore.lib built in
config/archives.csv's order (the RW 3.6 SDK's), reversed, and sorted by name gives the same pull order to the byte
(`/VERBOSE`, 2026-11-22, #3752). LINK goes through the libraries one at a time, each once per pass, the default
libraries (LIBCMT, LIBCPMT, by the objects' /DEFAULTLIB) after the command line's, and starts again from the first
while anything was pulled. In a library it walks the names still unresolved (its `Found` lines), not the members.
A default library a member asks for in the middle of a pass is searched in that pass (a three-object test: L1's m1
asks for zlibx.lib, which is searched after L2 and before L1 again). The same library given twice by the same path is
searched once a pass; by two paths, twice.

**Try:** a member's order only decides which of two members defining the same name wins, which none of RenderWare's
do. What sets the pull order is which names are unresolved when: each object's references (the five D3DX strings
asm/'s 008dd0cc data names pull `cpslegacyprogram.obj` and `cfxlprogram.obj` among rpworld's own members; the names
only config/aliases/ joins, which aliases.obj asks for after every object, change nothing: renamed in the objects
that ask for them instead, every member comes in the same order) and which library
is searched when (rwcore.lib's `d3d9dxttex.obj`, which only rpmatfx's `effectPipesD3D9.obj` asks for, is in the
original after the system libraries' thunks and before DELAYIMP's and LIBCMT's members, so a library with it was
on the command line there: link7.py gives rwcore.lib a second time, from another folder). Read `/VERBOSE`'s `Found`
and `Referenced in` lines for the member that comes out of place.
