# TaskJumpFall.cpp, part 3 (#261)

**Done:** 15 more functions of `Game/Task/TaskJumpFall.cpp`, so 153 of the chunk's 155 match (PR #1385; #1307 had been merged with the first 73 of part 2 before these reached its branch). Among them are the jet pack's `ProcessPed`, `ProcessThrust`, `RenderJetPack`, `DoJetPackEffect`, `ProcessControlInput` and `ProcessControlAI`, `CTaskSimpleJump::Launch`, `CTaskSimpleClimb::ScanToGrabSectorList` and `ProcessPed`, both `CreateNextSubTask`s still open, and all of `CTaskSimpleInAir`. `ProcessControlInput` and the climb's `ProcessPed` were written from the asm: Android's read touch input. PC's climb carries on from the idle anim when there's no pad, and the jet pack hovers on look-behind, strafes on the look buttons and is dropped on the exit button.

**Learned:** a `CVector2D` divided through `operator/` keeps a temporary that `/=` doesn't; `*= 1.0f / x` where Android divides; an `int8` for a bool expression decides `ebx` for the whole function; and an alias an accept adds can point at the wrong label and break the build silently (all in `docs/symptoms/`). Comparing variants by bytes that differ hid real progress when one register changed everywhere; a diff of the instructions with registers and addresses normalised away showed which variant was closer.

**Decided:** `CTaskSimpleGetUp::MakeAbortable` stays as it is: every shape tried has the immediate case's ending merged into the urgent case's, where the original keeps them apart. 6816a0, listed under this file, is `CTaskManager`'s constructor, already matched in `TaskManager.cpp`.

**Next:** `CTaskSimpleGetUp::MakeAbortable`, if someone finds what keeps the two endings apart.
