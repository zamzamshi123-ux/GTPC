# cl 13 rejects an initialised static in a brace-less case, so a DWARF with statics declared inside cases is mobile's text, not PC's

Family: data

**Symptom:** libGTASA's DWARF declares a function's statics on lines inside its switch's cases, and Android's text
has them there with no braces round the case, which clang takes. Written that way for cl, the file doesn't compile:
C2360, the initialisation is skipped by the next case label. `CStats::GetFatAndMuscleModifier` (559af0): the DWARF's
decl_lines put each case's tuning statics in that case (2885-3030); only the base levels and `MAX_HEALTH_MULT` are up
at the top. Android's text:

```cpp
    case STAT_MODIFIER_CLIMB_SPEED:
        static float CLIMB_FAT_MULT = 0.4f;
        static float CLIMB_MUSCLE_MULT = 0.2f;
        fModifier = 1.0f - CLIMB_FAT_MULT * CMaths::Max(0.0f, (GetStatValue(FAT) - BASE_FAT_LEVEL) / 800.0f);
```

**Try:** the original's text can't be that, so PC's source differs (class RV): either braces round each case or the
statics hoisted. The DIE's parent can't tell which, as LLVM 5 lists a block's statics at the function
([11-20-0715](2026-11-20-0715-a-no-location-dwarf-variable-listed-before-the-parameters-is-a-function-local-static-whose-scope-the-dwarf-cant-show.md)),
and standard C++ allows the brace-less form (only automatic locals can't be jumped past), so only cl 13 rules it out.
stw (#3665) measured the braced in-case statics in 559af0: they match with FIGHT_SPEED's `return fModifier;`, and
with a `break;` there they differ from +10b, as the hoisted ones do, so the bytes don't choose. The function keeps its
statics at the top with the RV note:

```cpp
// ... libGTASA's DWARF declares each case's tuning statics
// inside that case (decl_lines 2885-3030, only the base levels and MAX_HEALTH_MULT up here), as Android's text does, but
// cl 13 rejects that without braces (C2360: the initialisation is skipped by the next case label), so PC's source can't be
// mobile's form here (class RV)
float CStats::GetFatAndMuscleModifier(eStatModAbilities nAbility)
{
    static float BASE_FAT_LEVEL = 200.0f;
    static float BASE_MUSCLE_LEVEL = 50.0f;
    static float MAX_HEALTH_MULT = 176.0f;
    static float CLIMB_FAT_MULT = -0.4f;
```

**Landed with braces (stc, #3762).** The columns choose where the DIEs and the bytes can't. With a tab-indented
splice, braces round each static-holding case put every row on libGTASA's depth column, and the hoisted or unbraced
forms are one column short
([11-21-0240](2026-11-21-0240-a-uniform-plus-1-before-the-code-in-a-case-body-is-the-originals-deeper-case-indent.md)).
So the statics now sit in braced cases at their DWARF decl_lines, and the RV note above is gone (Stats.cpp:1924-2079).
FIGHT_SPEED's `return fModifier;` stays. The bytes and the `.data` order are the same. The 24 statics' data rows
were renamed, because each case's braces are a scope of their own: `?1?` became `?L@`, `?O@`, ... `?CL@`
(config/data/Game/Core/Stats.csv:142-168).
