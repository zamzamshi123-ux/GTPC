# na2: CCurves::CalcCurvePoint closer, CStuckCarCheck::Process unchanged

**Done.** `CCurves::CalcCurvePoint` (43c900, #33) went from 815 bytes off to 11, still a draft. Both blends are now
written with the `t` term first (`B * t + A * (1.0f - t)`), as `operator+` is a free function and cl evaluates its right
operand first, and the bend arm assigns its two sides to the function-scope `CoorsOnLine1` and `CoorsOnLine2` before the
blend, which is also a reason for those locals to be at function scope at all (Android's DWARF has them there, but its
source only uses them in the last arm). What's left is two one-instruction scheduling swaps in the last arm, after the
call to `CalcCorrectedDist` (`add esp, 10h` one `fmul` early) and the load of `resultCoor`'s pointer (one `fmul` late).

**Tried on CStuckCarCheck::Process** (465680, #57): `NewCoords` initialised at its declaration in each block (no temp at
all, frame 0x40 against 0x4c), and `FindNodeCoorsForScript` returning `RwV3d` (no change, 48 bytes). Its copies of the
returned vector still store each member as it's loaded.

**Learned.** docs/symptoms/2026-11-12-1413-a-cvector-blend-with-the-t-term-first.md.

**Next.** CalcCurvePoint's two swaps; the draft is otherwise the original's.
