# Maths.h defines Sqrt, RecipSqrt(n, d), Abs, Min, Max, Clamp and Eq after the class

Folded into docs/decompiling.md#cmathsmin-and-max on 2026-11-15.

Family: calls

**Symptom:** with CMaths::Min/Max as the original's if/else, count-fragile functions with no pad flip on which inlines
are defined in the class and which after it, though every function's code is the same: `PlayLoadedDialogue` (4e6f60)
differs by 2 bytes with only Min and Max out of the class, and the pads `Process_DW_HeliChaseCam` (51a740) and
`ConstructStatLine` (55a780) flip too.

**Try:** the original's layout, read from libGTASA's DWARF. The in-class declarations are on Maths.h lines 48-78 (Sqrt
61, RecipSqrt(float) 62, RecipSqrt(float, float) 63, Abs 70, Min 71, Max 72, Clamp 74, Eq 75); the definitions'
parameters have their own lines for Sqrt (184), RecipSqrt(n, d) (189), and the line table has Abs's `fabsf` at 210, Min
at 215-216, Max at 223-224, Clamp at 235-238 and Eq at 246. RecipSqrt(float) (62) and the rest stay one-liners in the
class. With all seven defined after the class in that order, 4e6f60, 51a740 and 55a780 match, and the pads that flip
are `Process_DW_CamManCam` (51b120, 113 bytes), `LoadHandlingData` (5bd830, 4) and PedGroup's `AllocateDefaultTasks`
(5f8180, 9). Moving only Abs, Clamp and Eq out leaves 51a740 and 55a780 off; moving Sqrt but not RecipSqrt(n, d)
flips 51a740 instead of 51b120 and 5bd830. The draft `GenerateOneRandomCar` (430050) goes from 3882 to 5732 bytes with
RecipSqrt(n, d) out of the class (a count effect: the code of every function in it is unchanged).
