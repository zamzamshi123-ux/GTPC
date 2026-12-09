# 2026-11-07: the non-matching build plays again

**Done:** `build/gta_sa_nonmatching.exe` faulted on New Game. It now goes through the intro and into the first mission under `tools/playtest.py` with 0 faults, judged by the sheet: CJ rides the bike down the alley.

**Learned:** there were two causes. Constants a draft has with no row in `config/aliases/` are discarded with no link error and read address 0: 313 references in 45 files, now 164 rows. The first to run was `loadGrassModelSet`'s format string, so the fault was in `_output` under `sprintf`, not `sscanf`. Five drafts used values their asm doesn't, and were fixed from it. Then `CShadowCamera::DrawOutlineBorder`, as Android has it, drew with no camera update, and it's now written from the binary.

**Decided:** only rows and sources changed, as tools are out of bounds for this work. Every `__real@` and `??_C@` of every placed section (4933 references) was read back through the linked exe, and none is wrong.

**Next:** `link_with_ld` could refuse a relocation from a placed section into `.unused`, which would make this a link error. Until it does, the check in [symptoms](../symptoms/) is run by hand.
