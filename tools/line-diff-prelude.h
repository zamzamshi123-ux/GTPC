// PC-only names, for compiling our text of a function in Android's file (tools/line-diff-fixup.py puts this ahead of
// the definition, with what it finds for the function itself). Only the line table is wanted, so a PC-only member is
// mapped onto an Android one of the same shape (a call for a call): the rows land on the same lines either way. A line
// here that doesn't compile in some file is commented out for that function.
// CPad: PC's names, and Android's nearest button of the same signature
#define CycleCameraModeUpJustDown CycleCameraModeDownJustDown
#define TargetJustDown ShiftTargetLeftJustDown
#define SniperModeLookLeftRight(p) LookAroundLeftRight()
#define SniperModeLookUpDown(p) LookAroundUpDown()
#define GetAnaloguePadLeft DPadLeftJustDown
#define GetAnaloguePadRight DPadRightJustDown
// CStreamingInfo's flags (PC's Streaming.h; Android's enum is the status, STRINFO_*)
#define STREAMING_BIGFILE 4
// RwRGBA has a constructor in Android's RW, so PC's `RwRGBA c = {r, g, b, a}` is written `RwRGBA c = PC_RGBA(r, g, b, a)`
static inline RwRGBA PC_RGBA(int r, int g, int b, int a) { RwRGBA c; c.red = r; c.green = g; c.blue = b; c.alpha = a; return c; }
