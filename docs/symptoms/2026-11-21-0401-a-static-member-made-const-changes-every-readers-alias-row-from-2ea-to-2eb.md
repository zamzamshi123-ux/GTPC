# A static member made `const` changes every reader's alias row, `2EA` to `2EB`

Family: tools

**Symptom:** a static data member becomes `const` (as Android's header has it) and the files that were edited for it
build, but an alias row elsewhere still names the old symbol. `CTheScripts::DbgFlag` became `static const Bool8`
(script.h:619); script3, script5 and script12's rows were renamed, and Radar.csv:139 kept
`?DbgFlag@CTheScripts@@2EA` (aud11, #3655).

**Try:** grep all of `config/aliases` for the old name, not only the touched units' files. The `const` is in the
member's mangled name (`2EA` a plain `Bool8` static member, `2EB` a const one), so every file that reads the member
(Radar.cpp reads it at 1789 and 1988) references the new name, and the old row defines a name nothing references. It
built and matched either way, which is why it was missed. Radar.csv:139 is now:

```
?DbgFlag@CTheScripts@@2EB,_ZN11CTheScripts7DbgFlagE
```
