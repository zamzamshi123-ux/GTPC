# A jump table whose entries all go to one block is several cases with identical bodies

Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.

Family: flow

**Symptom:** the original switches through a jump table whose entries all point at the same block (`CFont::SetScaleLang`,
7193a0: `dec eax; cmp eax, 3; ja default; jmp [eax*4 + table]`, four entries to one `fmul`), where cases sharing one body
(`case 1: case 2: case 3: case 4: ...`) compile to a range check (`test al, al; jle; cmp al, 4; jg`). In the same
function the default stored the untouched argument with `fld`/`fstp` where a plain assignment copies it through a
register.

**Try:** give each case its own copy of the body. Written as stores in each case, the copies didn't merge (each took
other registers); written as a change to the argument with the stores after the switch, they did, and the default's
copy went through the x87 stack too, as the argument now lives there:

```cpp
    switch ((Int32)FrontEndMenuManager.m_PrefsLanguage)
    {
    case 1:
        fWidth *= 0.8f;
        break;
    case 2:
        fWidth *= 0.8f;
        break;
    ...
    }

    Details.ScaleX = fWidth;
    Details.ScaleY = fHeight;
```

That matched. The same with `case 1: case 2: case 3: case 4: fWidth *= 0.8f; break;` gave the range check again (34 bytes
off).
