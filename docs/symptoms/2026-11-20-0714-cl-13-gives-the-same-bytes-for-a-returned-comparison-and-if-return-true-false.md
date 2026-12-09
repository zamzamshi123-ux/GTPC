# cl 13 gives the same bytes for a returned comparison and an if returning TRUE or FALSE

Family: flow

**Symptom:** libGTASA's rows show an `if` and returns on the closing brace
([11-19-1233](2026-11-19-1233-a-ret-row-at-the-closing-brace-is-a-return-per-path-a-return-var-has-a-row-of-its-own.md))
for a getter our text writes as `return a == b;` or `return x != false;`, or a single return where ours has early
returns, and you need to know whether cl 13 cares.

**Try:** take libGTASA's form; for small getters cl doesn't tell them apart. epi (#3559) found `return a == b;` and `if (a == b) return TRUE;
return FALSE;` (and the `!x`, `!= false`, `a || b` and ternary variants) the same bytes in all 15 getters it tried, and
landed the if forms: CLocalisation's GermanGame, FrenchGame, Metric, ScreamsFromKills, ShootLimbs, KnockDownPeds,
KillFrenzy, StealFromDeadPed, KillPeds and PedsOnFire, CPhoneInfo::IsMessageBeingDisplayed (`return
pPhoneDisplayingMessages == &ms_aPhone[Index];`), TakeJPegPhoto (`return CWeapon::ms_bTakePhoto ? true : false;`),
CMenuManager::CheckRedefineControlInput (`return m_fieldec || pControlEdit;`) and
CCarFXRenderer::IsCCPCPipelineAttached. The condition's columns say which way the test was written (6 is
`\tif (germanGame)`, 7 is `\tif (!nastyGame)`):

```cpp
bool8 CLocalisation::ShootLimbs()
{
    if (!nastyGame)
        return false;
    return true;
}
```

The other way round, `CVisibilityPlugins::PluginAttach` (epilogue at 486:2, columns 10/32/38/62 with a tab) became one
`return (ms_atomicPluginOffset != -1 && ms_clumpPluginOffset != -1);`. A single exit with a local assigned in an if/else
in place of early returns kept the bytes in 6 of 7 functions (GetDistanceAttenuation, ChooseCollisionSoundID,
CreateRopeForSwatPed, GetRadianAngleBetweenPoints, GetDayNightBalance, ...). The seventh, CStats::GetFatAndMuscleModifier
(559af0, one epilogue at 3042:2), returns from inside a switch case in ours, and a `break;` there is 46 bytes off.
