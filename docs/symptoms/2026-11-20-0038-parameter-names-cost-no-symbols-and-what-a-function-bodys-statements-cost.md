# Parameter names cost no symbols, and what a function body's statements cost

Family: locals

**Symptom:** two counts disagree on a declaration's cost: 2026-11-19-1947 has "1, plus 1 per parameter, named or not",
and a later measurement (#3448's notes) "1 plus 1 per named parameter". And a payment for a count-fragile function's key
born in its .cpp (a string literal, a static, a file-level global) needs the cost of statements in the functions ahead of
it, which the declaration tables don't give.

**Seen (crB, 2026-11-20, cl 13.00.9466 with the build's flags and empty PCH):** the serial of `extern int gArr[10];` after
each construct, from the logging compiler's `constant ... key=` line for `gArr` (271 with nothing ahead):
- Declarations: `void ff();` 1; `void ff(int a, int b);` and `void ff(int, int);` both 3. In `struct S { int x; ... };`
  (8 alone) a member `void m();` adds 1, and `m(int a, int b)`, `m(int, int)`, `m(int a, int)`, `m(S *p, float f)`,
  `m(S *, float)` all add 3, static or not; a virtual one adds 6 either way. An in-class body `int m() { return x; }` adds 3,
  and with two parameters 5, named, unnamed or used. A definition in the unit: `void S::m(int a, int b) {}` adds 5 to the
  declaration, `void S::m(int, int) {}` 5 too, `void S::m() {}` 3; a free `void ff(int a, int b) {}` costs 4. **A
  parameter's name never changes the count**: 2026-11-19-1947 is right.
- Statements, against `void q(int *p) { p[0] = 1; }`: a bare block `{ }` 0; a named local 1 (unused too); a cast 1, even
  `*(int *)p` of an `int *`; `if` 1; `if`/`else` 2; `while` 3; `for (int i = 0; ...)` 4 (3 and the local); `if (x) goto e; ...
  e:` 3; `if (x) return;` 1; a ternary `p ? p[0] : 1` 0; a two-case `switch` 6; a new string literal 1, the same literal
  again 0; a function `static` 2, initialised or not; a float literal 0. These are the labels and locals the front end
  numbers (the `$L` and `$` numbers of a listing).

**Try:** count a declaration as 1 plus its parameters whatever their names. For a fragile function whose key is born in its
own file (52fe10, 55a780, 5bd830, 49b6a0, 4c2610, 518500's `"BUSTED"`, 51b850's static), the statements of the functions
defined ahead of it in that file are real levers: a local Android has and the draft dropped, an `if`/`else` the original
wrote where ours has a ternary (or the reverse), a cast, a literal. For a key declared in a header (5f8180's
CTaskComplexSequence constructor, TheText, TheCamera, AudioEngine), nothing in the .cpp after its includes moves it.

**Header inlines' parameter names are nearly all the original's already, and renaming them costs nothing (hin,
#3855).** hin compared every formal parameter of the 1,836 inline-only header functions' abstract DIEs with our heads
(`~/.cache/gtasa-pc/fm/hin/kit/pchk.py`, on cov's `ipan.jsonl`): only 25 names differed. Renaming them changed no
count (cwprobe kept every fragile function) and no bytes. Among them: `CPed::SetPedType(int32 PedType)` (DWARF 1009,
ours `nPedType`), `CRect(const CVector2D pos, float size)` (ours `vecCentre`/`fSize`), `CEntity::SetScanCode`'s
`nScanCode`, `CWeapon::SetFirstPersonWeaponMode`'s `OnOrOff`. Where the DWARF name is the member's own, the body needs
`this->`: CVector's and CVector2D's constructors take `x`, `y` and `z` and store `this->x = x;`, which row 22's paired
columns ([45 47 58 60 71 73] for CVector) fit, and a bare `x = x` would shadow the member
([11-20-1050](2026-11-20-1050-a-rename-is-byte-neutral-unless-the-new-name-shadows-a-member-or-global-the-body-uses.md)).
A type can differ too: `CWorld::GetLodPtrList` takes `int32`, not `Int32`. hin's PR was open when this was written.
