# 2026-11-13: the triage's nine "source" drafts (src9)

**Done:** worked through the nine drafts PR #2153's triage marked "source" (nearmiss/triage.txt), looking for the source
construct behind each. `CWaterLevel::CalculateWavesForCoordinate` (6e6ef0, #287) matches now, and its caller
`RenderHighDetailWaterTriangle_OneLayer` (6e8780) still matches with its body in the file. To get there, the shading goes
through a reference local (FAKEMATCH #2168). New lines in the comments of GetMovieMedia (4e7990),
RequestPedConversation (4e50e0), ReadObjectNamesFromScript (486720) and ChooseCivilianOccupation (612f90).
FireSniper (73aac0), pluginEnvMatStreamWriteCB (5d8cd0), copyAtomicGeometry (5dd100) and
CTaskComplexGotoDoorAndOpen::CreateFirstSubTask (66bd40) were only read: earlier notes had covered what I would have tried.

**Learned:** cl 13 records how a function uses each pointer parameter. When the only use is as the target of a store,
callers in the same file treat the local they passed as a plain local after the call, and drop its later stores. Copying
the parameter into a local (a reference or a pointer) turns that off (symptom 2026-11-13-0720-a-callee-that-only-stores...).
GetMovieMedia: `mov eax, imm32` comes from assigning the constant to a variable that's then returned, and `mov ax, imm16`
from returning the constant directly. RequestPedConversation: the side of the `==` doesn't decide which GetAllocatedVoice
is called first.

**Decided:** kept the reference local and opened #2168 rather than leave the draft: the function and its caller both
match with it, and Android's DWARF has no such local (only the unused floats Shad1 and Shad2), so it's tagged.

**Next:** #2168 (a natural use of pResultShading besides a plain store). For FireSniper's dead `bl`, apply the same idea:
a use of `bFiredByPlayer` that cl removes only after register allocation.
