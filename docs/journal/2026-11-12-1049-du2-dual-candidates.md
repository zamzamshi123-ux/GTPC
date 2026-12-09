# du2: dual candidates in Game/N* onwards

**Done:** went through the functions of `config/rewritten.csv` in units `Game/N*` onwards and outside `Game` (not Audio)
that are drafts or still asm: 50 of them. None can be dual today, so nothing was recorded.

- The ten in `Game/Unknown` (401000 to 403c88) are the only ones with `certain` Steam rows. Four are hand-written assembly,
  and the MD5 C functions are a prebuilt object that neither cl 13 nor VC10 compiles to, even with optimisation off
  (`docs/symptoms/2026-11-12-1049-the-md5-object-is-prebuilt.md`). Claimed on #1 and released.
- The other 40 are `patched` functions, and `config/steam.csv` has no function row for any of them but a `light` one for
  `6af420`, which is zsrv's Automobile.cpp anyway (`docs/symptoms/2026-11-12-1050-patched-functions-have-no-steam-row.md`).

**Decided:** not to pair them by hand. `config/steam.csv` is outside what agents change, and a hand pair would carry no
confidence, while only a `certain` one counts as evidence.

**Next:** function rows for the patched functions in `config/steam.csv` (a tools job), after which these drafts can be
worked against VC10. Meanwhile, `--equivalent` is their only route.
