# A function-local static's declaration line places it, and one after a test's row is inside that test's block

Family: data

**Symptom:** libGTASA's DWARF has a function-local static (its DIE before the parameters or `this`,
[11-20-0715](2026-11-20-0715-a-no-location-dwarf-variable-listed-before-the-parameters-is-a-function-local-static-whose-scope-the-dwarf-cant-show.md)),
and ours declares it at the top of the function, before an `if`, or at file scope, as Android's text does.

**Try:** put it at its DIE's `DW_AT_decl_line`, read against the rows round that line. LLVM 5 lists every static at
function level, so the DIE's parent says nothing about the block, but the line does: a static whose line comes after a
test's row and before that block's end is the block's. aud7 (#3606) moved
`CCam::Process_1rstPersonPedOnPC`'s (50eb70) static: its DIE is at 5031, the `GetIsTypePed()` test's row is 5029:8
(`cmp r1,#3` / `bne` to 5234, the ped block's end) and the block's first local `posn` is at 5035, so the original had
5029 `if`, 5030 `{`, 5031 the static. Android has it before the `if`. Same bytes, Camera.cpp 0 failed:

```cpp
        if (CamTargetEntity->GetIsTypePed())
        {
            static bool FailedTestTwelveFramesAgo = false;
```

lds4 (#3612) placed eight more by their lines, each same bytes: `IKChain_c::MoveBonesToTarget`'s `testClampStuff`
(311, between `RtQuatRotate` at 308 and the `Limit` call at 313:16 inside its test), `cBuoyancy::ProcessBuoyancyBoat`'s
`MellowNormal` (665, in the inner loop before the 666 line that uses it), `AddSplashParticles`' `velCap` (882,
between `velMag` at 880 and the 883 test), `cTransmission`'s `FIRST_GEAR_EXTRA_VEL` (60) and `MAX_SPEED_LIMIT_RANGE`
(322), `CDoor::ProcessImpact`'s `POP_OPEN_DOOR_ACCEL_LIMIT` (254), `CTaskSimpleSwim::ProcessControlAI`'s
`SWIM_AI_PED_MOVESPEED_MULT` (2321) and `ProcessPlayerWeapon`'s `FORCE_CROUCH_RELOAD_ANIMS` (573, inside the
`bIsDucking` arm opened at 571):

```cpp
            RtQuatRotate(&pCurrNode->m_keyFrameQuat, &relativeAxis, angle, rwCOMBINEPOSTCONCAT);

            // libGTASA's DWARF lists it before `this`: a function-local static (L311, its use 312-313 in this block)
            static bool testClampStuff = true;
            if (testClampStuff)
                pCurrNode->Limit(m_blend);
```

lds (#3591) had measured the first seven as plain locals and kept them at file scope as "named constants", reading
a static as ruled out; their DIEs are all before `this`, so check where the DIE is, not only that it has no location. Moving a
file-scope global in changes its config rows
([the data row](2026-11-20-1706-a-file-scope-global-moved-into-its-function-as-a-static-keeps-cl-13s-bytes-but-needs-its-own-data-row.md)).
