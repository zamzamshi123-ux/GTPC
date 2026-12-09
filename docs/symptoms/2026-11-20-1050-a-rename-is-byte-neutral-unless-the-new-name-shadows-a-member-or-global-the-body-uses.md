# A rename is byte-neutral unless the new name shadows a member or global the body uses

Family: locals

**Symptom:** you're renaming locals and parameters to libGTASA's DWARF names, and a rename that should change nothing
makes try-func fail.

**Try:** check whether the DWARF's name is also a class member or a global used in that scope. lnm (#3570) renamed 193
locals and parameters in 125 untagged functions and got the same bytes in all of them. In 167 of those, Android's text
has our name and not the DWARF's; there the DWARF wins (CEventGroup::Flush's `pJoinGroupEvent` is `pEventToKeep` on
line 27). The two renames that failed were `CMatrix::SetTranslate` and `SetTranslateOnly` (`x/y/z` to the DWARF's
`tx/ty/tz`). The new parameter names hide CMatrix's own `tx/ty/tz`, so the stores become self-assignments, and try-func
caught the 2 differences:

```cpp
void CMatrix::SetTranslateOnly(float tx, float ty, float tz)
{
    tx = tx;    // the parameter, not the member: the store is gone
```

In the original the parameter has that name, so the member must have been written another way. lnm2 (#3577)
takes `this->tx = tx;` there. For `SetRotate`, where the DWARF's products `xx ... wz` hide CMatrix's `xx/xy/...`, it
writes through `GetRight().x = ...` instead. Its r15c splice puts that form at libGTASA's columns, which `this->xx =`
doesn't. So a shadowing rename needs a change to the body as well, and the columns choose which change.

How to tell which DWARF local one of ours is, when the names differ, is in
[11-23-1015](2026-11-23-1015-pair-a-local-with-a-differently-named-dwarf-local-by-declaration-line-block-type-and-the-use-rows-columns-and-rename-only-where-one-candidate-is-left.md)
(ren, #3920: 29 more renames, same bytes and counts).
