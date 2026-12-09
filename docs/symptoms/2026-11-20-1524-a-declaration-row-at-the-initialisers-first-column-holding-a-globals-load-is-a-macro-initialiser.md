# A declaration row at the initialiser's first column, holding a global's load, is a macro initialiser

Family: locals

**Symptom:** a DWARF local with no location has a row on its declaration line, at the column right after `name = `,
and the code on that row is a global's load that Android's text does somewhere else (an `if` line), not a call.

**Try:** read it as a macro initialiser. A macro's code all takes the macro name's column, so an expression whose every
instruction sits on one column at the start of the initialiser is a macro there. `GetFrameNodeName` (72fb30,
NodeNamePlugin.cpp; nol2 #3592): libGTASA loads gPluginOffset at 131:19, `\tchar *pExtData = ` ends at 18, and the
epilogue is on the closing brace (two returns,
[11-19-1233](2026-11-19-1233-a-ret-row-at-the-closing-brace-is-a-return-per-path-a-return-var-has-a-row-of-its-own.md)).
An r15c splice of this gives every row; Android's own form puts the load on the `if` row:

```cpp
const char *GetFrameNodeName(RwFrame *pFrame)
{
    char *pExtData = RWPLUGINOFFSET(char, pFrame, gPluginOffset);

    if (gPluginOffset > 0)
        return pExtData;
    return NULL;
}
```

cl gave the same bytes.
