# 2026-12-04: CREATE_BIRDS reads its coordinates as floats (GTA_FIXES, from SilentPatch, spC, #5007)

**Done.** SilentPatch's (MIT, by Silent) "broken CREATE_BIRDS script command" fix, rewritten as plain source under
`GTA_FIXES` in the command's handler (`CRunningScript::ProcessCommands2100To2199`, script11.cpp).

**Cause, in our source.** The handler assigns `ScriptParams[0]` to `[5]` to its float coordinates directly, so the
floats' bits are converted as integers (the six `fild` at 471967-4719c7 that SilentPatch turns into `fld`). A
coordinate of 28.0 (0x41e00000) becomes about 1.1e9: every bird a script made was millions of units away, and
`CBirds::Update` removed it.

main.scm (1.0) has two `CREATE_BIRDS`, both in SYND4 ("Ice Cold Killa"): one makes its birds at -2616.11 1408.63 6.5,
the other at 2682.42 1420.24 28.0 flying to -2630.36 1411.7 28.0. That one's X lost its sign in main.scm itself,
which SilentPatch also patches in the script's bytes at run time. main.scm's own bugs are left to the SCM project
(#5055, the maintainer's ruling on #5007), so only the handler is fixed here: the birds at -2616.11 come back, the
others are made in Las Venturas until main.scm is fixed.

**The change.** Under `#if defined(GTA_FIXES)` the handler reads its six coordinates as floats
(`*(float *)&ScriptParams[n]`), as the other commands do; the `#else` keeps PC's conversion.

**Checked** against the user's 1.0 main.scm (read in place, never copied): the two `CREATE_BIRDS` above are its only
ones. Not tried in game.
