# A "redefinition" error in a splice is a wrong overload pick, not a name clash

Family: tools

**Symptom:** a function of ours doesn't compile when the line-diff or DWARF sweeps splice it into Android's file, with
`error: redefinition of 'X'` and a note pointing at our spliced copy. It happens to overloads: three
`FxManager_c::CreateFxSystem`s (4a95c0, 4a9bb0, 4a9be0), `FxSystem_c::AddParticle` (4aa540), `CMatrix::operator=`
(59bbc0), `CPed::SetCurrentWeapon` (5e61f0) and nine more:

```
fxManager.cpp:272:26: error: redefinition of 'CreateFxSystem'
ours-fxManager.cpp:226:26: note: previous definition is here
```

**Try:** fix which definition is picked, never the name. The splice replaces one of Android's definitions with one of
ours. When it matches the wrong overload on either side, the definition that should have been replaced stays in the
file next to ours, with the same signature. Above, all three CreateFxSystem overloads picked our definition at line
226, and Android's twin of that one (272) was left in. p3e (#3588, kit `fm/p3e/kit/`) found 15 such errors: in 5 our
side was picked wrong (decorated-name `pick_definition`; `opick5.txt` names our definition by a line inside it), and in
10 Android's (`by_signature`, wrong where PC's parameter types differ; `apick5.txt` names Android's). With the picks
fixed they compile. The 160 functions already compared in the files p3e worked on gave the same results in all four
DWARF analyses before and after.
