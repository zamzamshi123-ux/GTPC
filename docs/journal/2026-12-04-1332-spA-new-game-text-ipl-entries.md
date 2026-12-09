# 2026-12-04: a New Game gets the text IPLs' pickups, car generators and stunt jumps back (GTA_FIXES, from SilentPatch, spA, #5007)

**Done.** SilentPatch's text IPL reload on a New Game (SilentPatch for GTA SA, MIT, by Silent, used with his
permission), rewritten as plain source under `GTA_FIXES`: `CFileLoader::LoadScene` keeps the lines and the new
`CFileLoader::ReloadSceneEntriesForNewGame` reads them again from `CGame::ReInitGameObjectVariables`.

**Cause, in our source.** The text IPLs' `pick`, `cars` and `jump` sections are read once, at the first start
(`CFileLoader::LoadLevel`'s IPL lines through `LoadScene`). A New Game started from a game in progress goes through
`CGame::ShutDownForRestart` and `InitialiseWhenRestarting`, which clear them all: `CWorld::ClearForRestart` calls
`CPickups::ReInit`, `ShutDownForRestart` calls `CStuntJumpManager::ShutdownForRestart`, and
`ReInitGameObjectVariables` calls `CTheCarGenerators::Init`. Nothing reads them again, so that game had none of them:
the fire extinguishers and the other pickups placed by the IPLs, their parked car generators and their stunt jumps. A
load gets them back from the save (`CPickups::Load`, `CTheCarGenerators::Load`, `CStuntJumpManager::Load`).

**The change.** Under `#if defined(GTA_FIXES)`: `LoadScene` keeps each `pick`, `cars` and `jump` line it reads, and
`ReInitGameObjectVariables` reads them again through `LoadPickup`, `LoadCarGenerator` and `LoadStuntJump` when it's
not loading (in its `!FrontEndMenuManager.WantsToLoad` block, before the scripts start, as at the first start).
SilentPatch reads them again on a load too; here a load is left alone, as `CStuntJumpManager::Load` adds the saved
jumps to the pool without emptying it, so they'd be there twice.

**Checked.** The non-matching build with `--fixes` compiles and links it; the matching build is unchanged.

**Next.** #5007's list.
