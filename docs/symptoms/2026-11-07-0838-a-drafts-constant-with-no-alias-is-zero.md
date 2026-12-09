# A draft's constant with no alias row reads address 0

Folded into docs/decompiling.md#non-matching-builds on 2026-11-15.

Family: tools

**Symptom:** the non-matching build links and starts, then faults reading a low address where a draft uses a string or a float: `push 0` where a format string should be. `loadGrassModelSet` (5dd220) faulted that way on New Game, in `_output`, reading a null `format` for `sprintf(path, "models\\grass\\%s", ...)`. `_output` is shared by the `printf` family and the fault was first taken for `sscanf`'s, so read the map: `rdx` still held `aGrass0_1_dff`, which pointed at the caller. `ready_object` puts what isn't placed in `.unused`, which the script discards. A `__real@` or `??_C@` with no row in `config/aliases/` stays the object's own, in there, and `ld` resolves a reference into a discarded section to 0 with no message, so the link doesn't stop at them as it does for all else a draft refers to. 313 references in 45 files were like that.

**Try:** give each constant a row in the unit's `config/aliases/` file, with the label of the same bytes that the function's own asm uses: `??_C@_0BA@...,aModelsGrassS`. 301 of the 313 were in their function's asm. The others were drafts that were wrong: a value the asm doesn't have means the source is off (`*a-constant-a-draft-folded-isnt-in-the-binary*`). To list what's left, run this from the repo's root after `build.py --nonmatching`. It has to print nothing:

```python
import glob, sys
sys.path.insert(0, "tools")
import coff

for path in glob.glob("build/src-nonmatching/*.ready.obj"):
    obj = coff.Object(path)
    for section in obj.sections:
        if section["name"][:2] in (".f", ".x"):
            for offset, index, _ in section["relocations"]:
                symbol = obj.symbols[index]
                if symbol["section"] > 0 and obj.sections[symbol["section"] - 1]["name"] == coff.UNUSED:
                    print(path, section["name"], hex(offset), symbol["name"])
```
