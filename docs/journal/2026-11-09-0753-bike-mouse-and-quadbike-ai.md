# 2026-11-09: CBike::ProcessControlInputs and CQuadBike::ProcessAI

**Done:** `CBike::ProcessControlInputs` (`6be310`, #274), a draft since #1112 and one of the two left in Bike.cpp's chunk,
matches with #1207's fix: the mouse is read through `CPad::GetAmountMouseMoved()` in the `!= 0.0f` tests and the products,
with nothing else changed (the steering square stays a file `static`). `CQuadBike::ProcessAI` (`6ce460`, #280), free
and never tried, matches from Android's text with PC's changes.

**Learned:**
- The `GetAmountMouseMoved()` getter fixes the flipped mouse product in Bike.cpp as it did in Automobile.cpp. CQuadBike's
  `ProcessControlInputs` draft (Almamu's) has the same flipped `fld y; fmul flt_871ad8` and reads the member directly,
  so it is the next place to try it.
- QuadBike's ProcessAI: PC tests `CCamera::m_bUseMouse3rdPerson` where Android tests for a keyboard, takes each dot product
  once, subtracts the steering's share of the lean angle with the lock times PI/180 (Android divides by the negated lock),
  tests the in-air case first and caps the speed with `MIN(0.1f, Magnitude())`. The time step goes in the
  `ApplyTurnForce` call as Bike.cpp has it (two symptom files).
- `try-func --accept` wrote `?Min@CMaths@@SAMMM@Z,max` once more: QuadBike.csv's row is `_ZN6CMaths3MinEff`.

**Next:** Bike.cpp's chunk has only `ProcessControl` (draft) left. QuadBike's two drafts are Almamu's.
