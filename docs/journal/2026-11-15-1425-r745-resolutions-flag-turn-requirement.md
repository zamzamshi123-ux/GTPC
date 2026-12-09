# 2026-11-15: r745, the exact requirement for Resolutions' missing round-robin turn

**Done:** worked 745920 `Resolutions`, the cleanest pure-rotation draft (#2612, #2622), with rothook's pick log and
try-func on 26 forms of its flag test. It stays a draft (222 bytes off). Its comment has the exact requirement.

- The pick log confirms #2612: ours takes the `lea eax` for RwEngineGetVideoModeInfo (pointer to ecx) and then nothing
  until the WIDESCREEN rwsprintf's loads, which the original takes one turn later (edx, eax, ecx, edx, eax). The
  original's flag in ecx is itself that missing pick: a coloured flag in ecx wouldn't move the pointer.
- The dword `and` comes back with any second use cl folds late (#2626, #2636). Where it lands decides the rest: an int
  local is coloured eax (102 bytes, every later register still one off); with a bool conversion it gets a stack home, the
  `and` is picked in ecx and every register after it is the original's, but a `mov [esp+8], ecx` store stays. A byte
  local gets a slot and a stored `and cl, 1`. Symptom 2026-11-15-1425 has the rule.
- Natural forms (byte, bool or int locals, a local outside the loop, a second def, `continue`, nested ifs, `!= 0`,
  `F && F`) all give the base 222 bytes or the coloured eax. The function is PC only (no libGTASA rows, nothing in
  Android), so no form is backed anyway; nothing was accepted.

**Next:** the form needs a compiler temp local to the flag test's block with two uses there (or a narrowing blocked
some other way) and nothing left of the second use. Scratch variants are in `build/sr/ed` of the r745 worktree
(gen*.py write the edit scripts; `build/sr/run.sh <names>` runs them through try-func).
