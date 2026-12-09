# 2026-11-24: sw, the layout map, `build.py --nonmatching --link7` and the switch behind one constant (#3736)

**Job (maintainer):** everything LINK 7.0 needs to replace GNU ld but the function order (#3750), so that flipping
build.py's default is one line when that lands: the tools that read ld's map, the non-matching build's link, CI and
ide/, measured after both links ([fin](2026-11-24-0530-fin-build-py-link7-and-event-cpp-is-the-yc-unit.md) left
these as the plan's steps 4 to 8 in ROADMAP.md).

**Done:**
- *The layout map.* `build.py --link7` wrote no ld map, so after it try-func.py and the rest read an earlier build's,
  or none. LINK's own map can't stand in: it lists publics by address with their objects, not the input sections, and
  until the order is in it's LINK's layout, not the script's. So `link7.write_layout` writes the script's layout as
  ld's map has it, from build/gta_sa.ld, the objects it names and its .rsp, and `--link7` writes it to
  build/obj/gta_sa.map before LINK runs. No tool changed: they read the same file after either link.
  - What ld's map does that it copies: an input section's names but those the script assigns (ld lists an alias over
    an object's definition only with the script's assignments), every assignment where it comes and twice if it's
    there twice (`?Clone@CTaskSimpleLookAbout@@...` is both an alias and a label row), `*fill*` rows and `FILL mask`
    lines (`FILL(0x0)` prints `00`, `FILL(0)` `00000000`), output section sizes rounded to 0x200 but `.bss`'s,
    `/DISCARD/`'s patterns, the LOAD lines, and `___ImageBase`, the one ld name LINK defines too.
- *The non-matching build:* `build.py --nonmatching --link7` is `link7.link(nonmatching=True)`, LINK's link into
  build/link7/gta_sa_nonmatching.exe in the matching build's layout's object order. It needs a matching build first
  (either link's); unlike `link7.py --nonmatching`, not one that matched, as the order is all it takes from it.
- *The switch:* `LINK7_BY_DEFAULT = False` in build.py, read by `main()` only, so the tools that link through build.py
  for trials of their own (securom.py, make-patch.py, check-relocation.py's moved link) keep ld either way. With it
  True, `--ld` links with ld. ide.py imports it: NonMatching is then `build.py --nonmatching` alone, with no check for
  GNU ld.
- *CI:* report.yml runs `build.py --nonmatching --link7` and `build.py --link-only --link7` on main after the report
  is uploaded, `continue-on-error`, until the switch. verify.yml is unchanged: its steps follow build.py's default.

**Measured:** see the pull request for the tree. On the ld build's script, the layout is ld's map line for line but
for ld's 17 other own names (`__image_base__`, `__dll__` ...), the 10 empty `COMMON` rows ld adds at `.bss`'s end,
its `.reloc` and its list of discarded input sections (rows of no output section to `ld_inputs`, which its callers
skip). Every map reader of tools/ (try-func's labels, assigned and asm labels, check-relocation's symbols,
data-coverage's sections, names, labels and LOAD lines, link7's `reference_map`, `ld_rooms`, `ld_inputs`,
`object_order`, bss-order's names) gets the same from both but those 17 names. With ld's map and then the layout in
build/obj/gta_sa.map, try-func.py `--all`, check-relocation.py, data-coverage.py, bss-order.py, `link7.py
--nonmatching --check` and `--emulate-order --emulate-copies --compare` print the same. `build.py --link7`'s map is
the layout byte for byte; after it, try-func.py, data-coverage.py and link7.py refuse with "get build.py to matches
first", as after any build that doesn't match.

**Left before the default can flip:** the function order (#3750) and the two copies (#2781, #2892), so that `build.py
--link7` matches; then `LINK7_BY_DEFAULT = True`, report.yml's two LINK steps removed, and the gate `link7.py
--nonmatching --check` either dropped or run after `build.py --nonmatching --ld --link-only` (it compares with ld's
exe). binutils stay in nix/ci-shell.nix for `--ld` and the trial links. A non-matching build from nothing needs a
matching build first under LINK (today ld's needs none). ide/vs2002's Matching becomes its native link (Phase 3).

**Gates:** see the pull request.
