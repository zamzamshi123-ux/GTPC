# When a form rests on Android's text, `git log -L` it, name the commit, and say when the rows can't decide

Family: tools

**Symptom:** a change takes a form from Android's text because libGTASA's rows and DWARF fit it, but they fit the
form we had too. The note says "Android's text" as if that were one fixed thing. Android's files have been rewritten
many times since their first import: by PC-forms waves, arm64 row passes and DWARF passes. So the form you copied may
be a later Android commit's reading, not its import's.

**Try:** run `git log -L '/<function>/,+N:<file>'` in `../gtasa-android` over the lines you took, and cite the commit
that wrote them. Where the rows can't tell your form from another one, say that in the note too, and name the text
you followed. aud17 (#3717) did this for nol5's (#3714) CQuadTreeNode::FindSector (QuadTree.cpp:204-209). Android's
first import (#125) had an unused `Int32 ChildIndex;` and `return -1;`. Its arm64 rows pass (#2012, commit 7a79b2d,
which isn't a PC-forms wave) changed that to `Int32 ChildIndex = -1;` and `return ChildIndex;`. The DWARF backs the
initialiser (const -1 at 311, after `bTop`), but not the return. libGTASA's `moveq r0,#-1` is on the test's row
(314:5), and the return has no row of its own. So the note now reads:

```cpp
    Int32 ChildIndex = -1;  // the DWARF's const -1 (QuadTree.cpp:311, after bTop)

    // `return ChildIndex` is Android's text (from its #2012; its first import had `return -1`): libGTASA's rows can't
    // tell the two apart, as the -1's move sits on the test's row (314:5) and the return has no row of its own
```

The same check found that ProcessLightsForEntity's `DotProduct(TheCamera.GetPosition() - Pos, DirR)`
(Coronas.cpp:1134) and its `Int32 F` (Coronas.cpp:1156) come from Android's import (#364), and nol3's
RenderTheScriptDebugLines `Int16 C` (#3703, checked by aud16) from #469. Neither came from a PC-forms wave, so neither
was a PC reading carried over. A form that rests on a later commit is still Android's text, but the commit tells a
reviewer how much the form is worth: whether it is the import's, another pass that read the same rows, or a PC-forms
wave that read PC's bytes. aud17 also left a lead: FindSector's rows show nested if-returns at depth 3 (330:4) and a
42-line body, which Android's ternary returns don't fit either.
