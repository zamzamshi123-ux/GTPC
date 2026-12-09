# 2026-11-09: stable keys for static initialisers

**Done:** `config/matched` rows can name a dynamic initialiser by the global it's for, `_$E[<decorated global>]`, and
the function it hands `atexit` by `_$Ed[<decorated global>]`, in place of `cl`'s `_$E<n>`, which counts every initialiser
in the file and so changes when a header gains one (`docs/symptoms/2026-11-08-2343-static-initialisers-feasibility.md`).
`coff.Object` works the keys out from each object, `functions()` has them next to the numbered names, so `build.py` and
`try-func.py` (`--all`, `--nonmatching`) resolve them with no other change, and `local_name` gives an `atexit` function's
`__local_` alias by its key. `try-func --accept` writes the key. #1172's five rows (TimeCycle.cpp's three, Events.cpp's
two) and the nine `__local_..._$E<n>` aliases already on `main` (Collision, Automobile, specialfx, TimeCycle, Events)
were converted.

**Learned:** the last reference to data is the global an initialiser is for: TimeCycle.cpp's `unk_b7cb20` copy reads
`CWeather::OldWeatherType` first and stores last, Automobile.cpp's `vecTURBAR` reads two vectors first, and a float
initialiser reads its constants before its `fstp`. The first reference would have keyed those by what they read, and
the header floats that divide by the same `50.0f` would have shared one. `cl` gives `const float`s set at run time
undecorated names (`_unk_f1`). Function-local statics' destructors are `_$E<n>` in `.text$yd` too, referenced from the
function, and drafts add numbers: Collision.cpp has `_$E4` in both objects and `_$E7`, `_$E8`, `_$E10` only in the
`NONMATCHING` one, so a draft above an accepted initialiser would have shifted it between the two builds.

**Decided:** `_$E<n>` stays accepted, as it is the symbol's real name and the fallback for a key that's ambiguous; the
rows were migrated so nothing on `main` depends on a number. A key with no function or several stops the build with
the key, the unit and the `_$E<n>` names it matched.

**Next:** the rest of #383/#384 can be accepted file by file with keys; the six header `const float`s can go in a
header now without breaking accepted rows.
