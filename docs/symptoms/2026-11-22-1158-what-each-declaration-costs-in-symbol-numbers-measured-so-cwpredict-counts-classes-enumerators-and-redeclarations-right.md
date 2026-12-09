# What each declaration costs in symbol numbers, measured, so cwpredict prices classes and redeclarations right

Family: tools

**Symptom:** cwpredict.py (crO's, crU's copy; [11-21-0444](2026-11-21-0444-a-diffs-count-cost-per-fragile-unit-is-predicted-from-one-logging-compile-per-unit-and-a-64-shift-map.md))
priced a change wrongly, both ways. Five passes of 2026-11-22 found it:

- blk (#3792): TaskAnims.h's CTaskSimpleHitFromBehind and CTaskSimpleHitWall, which no fragile unit uses, priced +44;
  try-func saw +4. cheat.h's two enumerators in CCheat's enum priced 0; they're +2.
- lds12 (#3799): a local in a header inline costs one symbol in every unit that reads the header, called or not.
- ext (#3802): a function declared again still costs 1 + its parameters, but an `extern` declared again costs 0, where
  cwpredict took off 1 for each one removed.
- mem (#3801): a pad replaced by exactly one member of the same size costs 0, and each extra member 1.
- rwt (#3783): under VC6 a type declaration costs a symbol, and cwpredict had no VC6 model.

**Try:** price a change with crX's copy of the tools (`~/.cache/gtasa-pc/research/crX/bin/`; README-crX.txt there).
crX recalibrated their counter, symcount.py, against black-box compiles. `calib.py` writes a scratch file of
declarations with a marker global between each pair. One `il-dump.py` compile then numbers the markers, and a
declaration's cost is the next marker's number less its own, less 1. `--warm` compiles every declaration twice, the
second time in a namespace of its own. The second copy's cost is the steady state that a big unit has already reached.
The specs are in `research/crX/spec/` and the measurements in `meas/`. `selftest.py` gets 316 of 326 declarations
right; the 10 it misses are the kinds under "Still not modelled" below.

What cl 13 (C1XX 13.00.9466) charges, in symbol numbers:

| Declaration | Cost |
|-|-|
| `typedef`, `extern`, global, data member | 1 per declarator; `using NS::x` 0; a namespace 0 |
| a variable declared again (an `extern` twice, a header's `extern` and its definition) | **0** |
| function declaration, no body | 1 + parameters. `f(void)` **has one parameter**, `f()` none. Names and default arguments are free. A redeclaration costs the same again |
| an overload of a function declared before (file scope; not in a class) | **+1** |
| an `extern` or prototype inside a function body | 1 (an `extern`), more for a prototype (not modelled) |
| function pointer (typedef, variable or member) | 1 + its parameters |
| friend function / friend class | 1 + parameters / **0** |
| enum | 1, + 1 per enumerator, **at the enumerator's line**; inside a class too |
| class, struct or union | 7: the class and its implicit members. A nested or anonymous one costs 7 again |
| any user constructor | -1 (it stands in for the default one); a copy ctor or `operator=(const X &)` -2 more |
| static data member | 2 (its definition `X::y` 0; one of a class with a constructor, 3: its initialiser) |
| first virtual function of a class with no polymorphic base | **+3** once (the next ones only 1 + parameters) |
| class with a polymorphic base | **+2** |
| class whose base has a virtual destructor | **+5** (the implicit one); a declared destructor takes it back |
| class whose base has a non-virtual user destructor, or with a data member of a class that has one | **+4** (the implicit destructor) |
| destructor declared | 4, or 5 if virtual (own or inherited); it takes the implicit one's 4 or 5 back |
| a base with constructors but no default one | -1 (-2 if polymorphic and the class declares no constructor) |
| forward declaration | 1 for a new class, 0 for a known one |
| class template forward declaration (`template <class T> class SArray;`) | 1 (dod2, #3862) |
| free function definition | 2 + parameters, also when declared before |
| member definition, in or out of the class | 2 + parameters, +1 (`this`) unless static |
| constructor body | 3 + parameters |
| **first inline constructor body of a class whose destructor is virtual** | **+6** (its first parameter free) when that destructor is the implicit inherited one, +4 when it's declared without a body |
| destructor body in the class | its declaration + 2, + 4 if virtual |
| member function returning a class by value | +1 (a free function: 0) |
| in a body | local 1, static local 2 (+3 of a class with a constructor), string literal 1 the first time the unit has it, `if` 1, `else` 1, `while`/`do` 3, `for` 3 (+1 a declared counter), `switch` 2 + 2 per case, `goto` 1, label **1**, cast 1 (each C-style or named cast, wherever it's parsed; a functional `T(x)` 0: [11-23-2320](2026-11-23-2320-every-c-style-or-named-cast-costs-its-unit-one-symbol-wherever-its-parsed-a-functional-cast-costs-none-and-libgtasas-conversion-column-shows-whether-the-cast-was-written.md)), `sizeof` 1, `new` 4 of a class with a constructor (2 otherwise), `delete` 2. Calls, `return`, `?:`, float literals and bare blocks are free |
| global of a class with a constructor | 1 + 3 (+2 with a destructor, +1 an array) |
| class template | 3 + 1 per member or member function (its bodies aren't parsed: a body costs 1 + parameters); a function template 1 + parameters |

The constructor row makes a body-less `X();` in a class that declares no other constructor free: 1 for the
declaration, less 1 for the default constructor it stands in for. dod2 (#3862) landed six of them from libGTASA's DWARF
for nothing: `CTrainDoor()` (door.h:16), `CFont()` (font.h:125), `CHud()` (hud.h:46), `CDefaultAnimCallback()`
(TaskAnims.h:62), `CTaskTypes()` and `CTaskCategories()` (TaskTypes.h:10, 405). Nothing constructs these classes, so
no unit has to call or define the constructor. dod2's `template <class T> class SArray;` (TaskBasic.h:815) is
TaskManager.h's form, which TaskBasic.h needed for its two `CountTasks(SArray<CTask *> &)` declarations (:793, :1300).
It cost 1, and placed after PedGroup's key it reached only EventHandler and train.

The +44 against +4 was the derived-class rows. CTaskSimpleHitFromBehind is 7, + 2 for the polymorphic base, + 5 for the
implicit virtual destructor, - 1 for the base without a default constructor. Its inline constructor is 3 + 6 and its
literal 1. Clone with its `new` is 3 + 4, and IsInterruptable 3 + 1. That makes 34 each, 68 for both, which is 4 mod 64:
the "+4" was the number mod 64. il-dump on Camera.cpp, with and without the two classes on 0276c70aa, measured 68. The
"0 for the enumerators" was the counter booking an enum at its first line, so enumerators added in the middle fell
outside the diff's hunk. The counter now books each enumerator at its own line.

VC6 (RenderWare's `.c` files): struct or union 1 + 1 per member (no implicit members), enum 1 + 1 per enumerator,
typedef 1, forward struct 1. The struct's 1 is its tag's: `typedef struct X X;` ahead of the definition costs 2, and the
definition then only its members. So rwt's RpClumpLightExt, a typedef and a two-member struct, costs 4. A pad of 5
`extern`s costs 5. A declaration costs 1 for `()`, 2 for `(void)`, 1 + 2 per parameter when they're all named,
and 1 + 1 or 1 + 3 for one, or two or three, unnamed parameters. A redeclaration costs its parameter count. A
definition costs 2 + parameters, + 1 if it has any parameter (or `(void)`), + 1 for an empty body, - 1 if declared
before. Body statements cost as in cl 13.

Still not modelled, so measure these: an instance of a class template (its first use, about 10) and a deduced call of
a function template (+4 per call). Also a by-value struct returned into a caller's local (+1), a block-scope prototype,
and a global with a dynamic initialiser (+3 or more). The counter also doesn't know the once-per-unit costs a big unit
has already paid: the first `delete`, and a base's implicit constructor, defined the first time an inline derived
constructor calls it (+2).

**Checked** on main 0276c70aa (crX's cwbase and `cwprobe --full`). `valid.py` applies one patch and runs cwpredict.
Then it runs `il-dump.py` on every fragile unit that reads an edited file, before and after the patch. A key is a
symbol's number, so its measured delta is that symbol's number after less its number before. Last, `cwprobe.py --shifts
0:0` on the same units gives the verdicts. There were 20 patches: today's ten cases, re-made on main, and ten header
edits picked at random from the 154 headers that three or more fragile units read. The key deltas came out right in
**261 of 261** function checks. For the verdicts, **244 KEEP or DIFFERS agreed with cwprobe, none disagreed**, and 17
were UNKNOWN: keys moved apart into an order no shift gives, which still need try-func (10 of those keep, 7 differ).

| Case | crU's counter | now | measured |
|-|-|-|-|
| #3802 put back (Camera.cpp's externs and prototypes, Init_overlay's RsRwInitialize) | Camera +32 (an extern -1 each, the definition after it missed) | Camera 0, Init_overlay +2 | 0, +2 |
| #3801 put back (pads in place of the DWARF members) | 0 | 0 | 0 |
| #3792's cheat.h enumerators | 0 (booked at the enum's first line) | +2 | +2 |
| #3792's Sprite.h float Set6Vertices2D | +14 | +14 in Sprite.h, which only StencilShadows reads, after its key: 0 | 0 |
| TaskAnims.h without HitFromBehind and HitWall | -44 | -68 | -68 (Camera, EventHandler, TaskPolice) |
| glass.h's `pModel` and VehicleAnimGroupData.h's `animGroup` (#3799) | +1 each | +1 each | +1 each (Init_overlay 5bd830 DIFFERS) |
| Frontend.h's `_pad9c` as four `uint32`s (#3801's rule) | +3 | +3 | +3 |
| Camera.cpp: `CamShakeNoPos` declared again / `extern CCamera TheCamera` again (#3802's rules) | +3 / +1 | +3 / 0 | +3 / 0 |
| random: a CAEExplosionAudioEntity subclass with an inline constructor | +13 | +19 | +19 |
| random: a function-pointer typedef with two parameters, and a typedef | +2 | +4 | +4 |
| random: an enumerator, a static member function, a static data member, a struct with a constructor, a header inline with a local and an `if`, two member declarations (an overload), a class-scope enum, a free declaration and a redeclaration | as now | +1, +3, +2, +10, +6, +6, +4, +6 | the same |

Use crX's copy as crU's, with the same commands (`cwbase.py` once per main, `cwprobe.py --full --json`, then
`cwpredict.py --repo WT --diff <base>`). It now also loads the class facts of the worktree's `src/`: bases,
constructors, virtual destructors and header-declared variables, cached. It counts a `.c` file as VC6. It adds a line the
diff doesn't touch when that line's cost changes, such as a definition whose `extern` is added or removed. For one
declaration, `symcount.py FILE --repo WT` lists what each line costs. A kind it doesn't model still needs try-func. So
does an UNKNOWN.

`il-dump.py` misreads a symbol record whose number bytes are printable characters. Stats.cpp's literals list as `2 C
s%??_C@...`: the `s` is the number's high byte and `%` the storage byte. `valid.py` reads the records from `--keep`'s
`gl` itself, starting each name at its `?`.
