# garages.cpp part 2 (#44)

**Done:** `CStoredCar::RestoreCar` matches from Android's source, once `CStreamingInfo::GetStatus()` returns `int32` as in
Android (with `uint8` the inlined `HasModelLoaded` loads the byte into `al` first). `CGarage::Update` (7.8 KB) is a draft:
Android's code with PC's own changes, the same size and instructions as the original but for one cross-jump and the
operand order of three float products.

**PC's Update differs from Android's in:** the bomb shops' help text for BOMBSHOP1/2 depends on `CPad::GetPad(0)->Mode`
(0-2: `GA_6`/`GA_7`, 3: `GA_6B`/`GA_7B`); the impound is a `switch (State)` with `bInHeightRange` set by `= false; if (...) = true`;
the hideouts' CLOSED state tests `Type != GARAGE_HIDEOUT_SEVENTEEN` with the car count and restores in the else branch; several
conditions are ordered differently (`Score >= 100`, `MyIndex == LastGaragePlayerWasIn`, rotaty doors' OPENING test first).

**The 10 earlier drafts** were retried against main's headers: they still differ only in the rewritten bytes their comments
describe, and all 10 start with a `jmp` into `.HOODLUM` in the cracked exe, so they're moved functions. Each comment says so now.

**Next:** Update's two remaining differences, see the symptom file next to this one.
